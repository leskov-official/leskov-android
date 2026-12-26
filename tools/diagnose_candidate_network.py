#!/usr/bin/env python3
"""Read-only network observation on a disposable Android emulator.

Only fixed-format aggregates reach public stdout. Raw emulator logs, packet capture,
Android address/socket records and subprocess diagnostics remain in temporary memory/files.
No account, permission grant, request injection, custom DNS, proxy or APK changes.
"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
import ipaddress
import os
from pathlib import Path
import re
import signal
import socket
import struct
import subprocess
import tempfile
import threading
import time
import unittest
import xml.etree.ElementTree as ET

PACKAGE = 'com.aistudio.leskov.musix'
APK_SHA256 = 'e75c32718707e6a9e2fc23d17c24a02efbfc27aa470e1660528067eec684a029'
TARGET = '104.21.33.93'
ADB = ['adb', '-s', 'emulator-5554']
TABLES = {'tcp': 6, 'tcp6': 6, 'udp': 17, 'udp6': 17}
# Fixed commands only; no targets supplied to the guest shell.
SNAPSHOT = '''
for f in tcp tcp6 udp udp6 raw raw6; do
  echo "@$f"
  cat "/proc/net/$f" 2>/dev/null || echo "@unavailable"
done
echo "@addresses"
ip -o addr show 2>/dev/null
echo "@netdev"
cat /proc/net/dev 2>/dev/null
echo "@routes"
ip route show table all 2>/dev/null
ip -6 route show table all 2>/dev/null
echo "@processes"
ps -A -o UID,PID,NAME 2>/dev/null
'''

class DiagnosticError(Exception):
    """Fixed public error message, never raw subprocess output."""

@dataclass(frozen=True)
class SocketRecord:
    protocol: int
    local_ip: str
    local_port: int
    remote_ip: str
    remote_port: int
    uid: int
    state: str = 'unknown'

@dataclass(frozen=True)
class Packet:
    timestamp: float
    source: str
    destination: str
    protocol: int
    source_port: int | None
    destination_port: int | None
    syn: bool

def normalized(address):
    ip = ipaddress.ip_address(address)
    if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped:
        ip = ip.ipv4_mapped
    return str(ip)

def decode_proc_address(value, ipv6):
    host, port = value.split(':')
    if ipv6:
        if len(host) != 32:
            raise ValueError('bad IPv6 address')
        # Linux prints little-endian 32-bit groups in /proc/net/tcp6.
        b = b''.join(struct.pack('<I', int(host[i:i+8], 16)) for i in range(0, 32, 8))
        address = socket.inet_ntop(socket.AF_INET6, b)
    else:
        address = socket.inet_ntop(socket.AF_INET, struct.pack('<I', int(host, 16)))
    return normalized(address), int(port, 16)

def parse_snapshot(text):
    section = None
    observed = set()
    addresses = set()
    sockets = []
    package_processes = set()
    interfaces = {}
    default_route = False
    for line in text.splitlines():
        if line.startswith('@'):
            if line == '@unavailable':
                section = None
            else:
                section = line[1:]
            continue
        if section in TABLES:
            fields = line.split()
            if fields and fields[0] == 'sl':
                observed.add(section)
                continue
            if len(fields) < 8:
                continue
            try:
                local, lp = decode_proc_address(fields[1], section.endswith('6'))
                remote, rp = decode_proc_address(fields[2], section.endswith('6'))
                uid = int(fields[7])
                # Unconnected UDP/listening sockets do not establish attribution.
                if rp and not ipaddress.ip_address(remote).is_unspecified:
                    sockets.append(SocketRecord(TABLES[section], local, lp, remote, rp, uid, fields[3]))
            except (ValueError, OSError):
                continue
        elif section == 'addresses':
            for match in re.finditer(r'\binet6?\s+([0-9a-fA-F:.]+)/\d+', line):
                try:
                    addresses.add(normalized(match.group(1)))
                except ValueError:
                    pass
        elif section == 'netdev' and ':' in line:
            name, values = line.split(':', 1)
            fields = values.split()
            if name.strip() != 'lo' and len(fields) >= 16:
                try:
                    interfaces[name.strip()] = (int(fields[1]), int(fields[9]))
                except ValueError:
                    pass
        elif section == 'routes' and re.match(r'^default\s+.*\bdev\s+', line):
            default_route = True
        elif section == 'processes':
            parts = line.split()
            if len(parts) == 3 and (parts[2] == PACKAGE or parts[2].startswith(PACKAGE + ':')):
                package_processes.add(parts[2])
    return sockets, addresses, observed, package_processes, interfaces, default_route

# tshark uses selected non-payload fields only. 'occurrence=f' uses the first
# header (encapsulated inner packets and IPv6 extension chains are not inferred).
FIELDS = (
    'frame.time_epoch', 'ip.src', 'ipv6.src', 'ip.dst', 'ipv6.dst',
    'ip.proto', 'ipv6.nxt', 'tcp.srcport', 'tcp.dstport',
    'tcp.flags.syn', 'tcp.flags.ack', 'udp.srcport', 'udp.dstport',
)

def parse_packet(line):
    parts = line.rstrip('\r\n').split('\t')
    if len(parts) != len(FIELDS):
        return None
    stamp, v4s, v6s, v4d, v6d, v4proto, v6proto, ts, td, syn, ack, us, ud = parts
    try:
        proto = int(v4proto or v6proto)
        source = normalized(v4s or v6s)
        destination = normalized(v4d or v6d)
        # TCP/UDP decoded fields identify the transport even after an IPv6 extension.
        if ts and td:
            proto, sport, dport = 6, int(ts), int(td)
        elif us and ud:
            proto, sport, dport = 17, int(us), int(ud)
        else:
            sport = dport = None
        return Packet(float(stamp), source, destination, proto, sport, dport,
                      proto == 6 and syn == '1' and ack == '0')
    except (ValueError, TypeError):
        return None

def isolated_uid(uid):
    # Android per-user isolated/app-zygote ranges; membership alone does not
    # establish which app owns the process.
    return 90000 <= uid % 100000 <= 99999

def matching_uid(packet, observations, app_uid):
    if packet.source_port is None or packet.destination_port is None:
        return 'unattributed'
    key = (packet.protocol, packet.source_port, packet.destination, packet.destination_port)
    # Exact tuple plus timestamp proximity. A socket may exist outside a polling
    # sample, or use a shared/isolated process; absence never rules out app activity.
    owners = {
        record.uid for stamp, record in observations.get(key, [])
        if abs(stamp - packet.timestamp) <= 2.5
        and (record.local_ip == packet.source or ipaddress.ip_address(record.local_ip).is_unspecified)
    }
    if owners == {app_uid}:
        return 'app-uid-correlated'
    if owners and app_uid not in owners:
        if all(isolated_uid(uid) for uid in owners):
            return 'isolated-uid-correlated-unassigned'
        return 'other-uid-correlated'
    return 'unattributed'

def capture_summary(lines, stages, addresses, observations, app_uid, time_offset=0):
    summaries = defaultdict(lambda: {
        'packets': Counter(), 'ports': defaultdict(set),
        'capture_counts': Counter(), 'app_public_packets': 0,
        'destinations': set(), 'syn_tuples': set(),
        'target': Counter(), 'ownership': Counter(), 'own_flows': set(),
        'own_destination_ports': defaultdict(set),
        'protocols_by_destination': defaultdict(set), 'tcp_syn_ports_by_destination': defaultdict(set),
        'own_protocols_by_destination': defaultdict(set), 'own_tcp_syn_ports_by_destination': defaultdict(set),
    })
    for line in lines:
        try:
            stamp = float(line.split('\t', 1)[0]) + time_offset
        except (ValueError, TypeError):
            continue
        stage = next((name for name, begin, end in stages if begin <= stamp < end), None)
        if stage is None:
            continue
        result = summaries[stage]
        result['capture_counts']['frames'] += 1
        packet = parse_packet(line)
        if packet is None:
            result['capture_counts']['non-IP-or-undecoded'] += 1
            continue
        packet = replace(packet, timestamp=packet.timestamp + time_offset)
        result['capture_counts']['decoded-IP'] += 1
        if ipaddress.ip_address(packet.source).is_loopback or ipaddress.ip_address(packet.destination).is_loopback:
            result['capture_counts']['loopback-excluded'] += 1
            continue
        if packet.source not in addresses:
            key = 'guest-destination-only' if packet.destination in addresses else 'neither-address-matched'
            result['capture_counts'][key] += 1
            continue
        result['capture_counts']['guest-source-matched'] += 1
        result['packets'][packet.protocol] += 1
        result['destinations'].add(packet.destination)
        result['protocols_by_destination'][packet.destination].add(packet.protocol)
        if packet.destination_port is not None:
            result['ports'][packet.protocol].add(packet.destination_port)
        if packet.syn:
            result['syn_tuples'].add((packet.source, packet.source_port, packet.destination, packet.destination_port))
            result['tcp_syn_ports_by_destination'][packet.destination].add(packet.destination_port)
        ownership = matching_uid(packet, observations, app_uid)
        result['ownership'][ownership] += 1
        if ownership == 'app-uid-correlated':
            target_ip = ipaddress.ip_address(packet.destination)
            if packet.protocol in (6,17) and target_ip.is_global and not target_ip.is_multicast:
                result['app_public_packets'] += 1
            result['own_flows'].add((packet.protocol, packet.source_port, packet.destination, packet.destination_port))
            result['own_protocols_by_destination'][packet.destination].add(packet.protocol)
            if packet.syn:
                result['own_tcp_syn_ports_by_destination'][packet.destination].add(packet.destination_port)
            if packet.destination_port is not None:
                result['own_destination_ports'][packet.protocol].add(packet.destination_port)
        if packet.destination == TARGET:
            # Only print the pre-existing public report's destination IP; other
            # destination addresses, DNS names, URLs and contents never leave memory.
            result['target'][(packet.protocol, packet.destination_port, ownership)] += 1
    return summaries

def bounded_ports(ports):
    values = sorted(ports)
    return ','.join(map(str, values[:40])) + (' (+more)' if len(values) > 40 else '')

def print_summary(summaries, stages):
    for name, begin, end in stages:
        result = summaries[name]
        count = sum(result['packets'].values())
        print(f'{name}: seconds={end-begin:.0f}; outbound IP packets={count}; '
              f'distinct destinations={len(result["destinations"])}; '
              f'distinct TCP SYN tuples={len(result["syn_tuples"])}')
        print('  Capture accounting: ' + ', '.join(f'{k}={result["capture_counts"][k]}' for k in
              ('frames', 'decoded-IP', 'guest-source-matched', 'guest-destination-only', 'neither-address-matched', 'loopback-excluded', 'non-IP-or-undecoded')))
        if not count:
            print('  no outbound IP packets observed in this stage')
        print('  protocol counts (IP numbers): ' + ', '.join(
            f'{key}={value}' for key, value in sorted(result['packets'].items())))
        for proto, ports in sorted(result['ports'].items()):
            print(f'  protocol {proto}: distinct destination ports={len(ports)} [{bounded_ports(ports)}]')
        print('  packet/socket correlation: ' + ', '.join(
            f'{key}={value}' for key, value in sorted(result['ownership'].items())))
        print(f'  distinct app-UID-correlated transport tuples={len(result["own_flows"])}; '
              f'public unicast TCP/UDP packets={result["app_public_packets"]}')
        for prefix, label in [('', 'guest'), ('own_', 'app-UID-correlated')]:
            protocol_max = max(map(len, result[prefix+'protocols_by_destination'].values()), default=0)
            syn_port_max = max(map(len, result[prefix+'tcp_syn_ports_by_destination'].values()), default=0)
            print(f'  {label}: maximum protocol count per destination={protocol_max}; '
                  f'maximum distinct TCP SYN destination ports per destination={syn_port_max}')
        for proto, ports in sorted(result['own_destination_ports'].items()):
            print(f'  app-UID-correlated protocol {proto}: destination ports [{bounded_ports(ports)}]')
        target = result['target']
        if not target:
            print(f'  reported destination {TARGET}: not observed')
        else:
            grouped = defaultdict(set)
            for proto, port, owner in target:
                grouped[(proto, owner)].add(port)
            for (proto, owner), ports in sorted(grouped.items()):
                seen = [p for p in ports if p is not None]
                total = sum(v for (n, p, a), v in target.items() if n == proto and a == owner)
                print(f'  reported destination {TARGET}: protocol={proto}; ports=[{bounded_ports(seen)}]; '
                      f'packets={total}; {owner}')

def command(args, timeout=30, check=True):
    try:
        result = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                timeout=timeout, text=True, errors='replace', check=False)
    except (OSError, subprocess.TimeoutExpired):
        if check:
            raise DiagnosticError('Required diagnostic command unavailable or timed out') from None
        return ''
    if result.returncode and check:
        raise DiagnosticError('Required diagnostic command failed (raw output intentionally withheld)')
    return result.stdout if not result.returncode else ''

def adb(*args, **kwargs):
    return command(ADB + list(args), **kwargs)

def wait_boot(emulator):
    deadline = time.monotonic() + 360
    while time.monotonic() < deadline:
        if emulator.poll() is not None:
            raise DiagnosticError('Emulator terminated before Android boot completed')
        if adb('shell', 'getprop', 'sys.boot_completed', timeout=5, check=False).strip() == '1':
            return
        time.sleep(3)
    raise DiagnosticError('Android boot did not complete')


def passive_status():
    # Only existing Android state is read; no ping, DNS lookup, curl or route change.
    raw = adb('shell', 'dumpsys', 'connectivity', timeout=12, check=False)
    match = re.search(r'Active default network:\s*(\d+)', raw, re.I)
    if not match:
        connection = 'no-default-network-reported' if raw else 'unavailable'
    else:
        network = match.group(1)
        records = [line for line in raw.splitlines() if
                   re.search(r'network\{'+network+r'\}', line, re.I) and 'Capabilities' in line]
        if records:
            connection = 'default-validated' if any(re.search(r'\bVALIDATED\b', line) for line in records) else 'default-not-validated'
        else:
            connection = 'default-present-validation-unknown'
    return connection

def passive_screen():
    # Accessibility tree only, no tap/permission/dialog action. The XML stays
    # inside the disposable guest and process memory; publish classifications only.
    path = '/data/local/tmp/leskov-diagnostic-window.xml'
    try:
        dumped = adb('shell', 'uiautomator', 'dump', path, timeout=18, check=False)
        if not dumped:
            return 'accessibility-unavailable'
        raw = adb('exec-out', 'cat', path, timeout=8, check=False)
        root = ET.fromstring(raw)
        nodes = list(root.iter('node'))
        values = [node.get('text', '').strip().casefold() for node in nodes]
        values += [node.get('content-desc', '').strip().casefold() for node in nodes]
        if any(node.get('package', '').startswith('com.android.permissioncontroller') for node in nodes):
            return 'permission-dialog-visible-not-granted'
        if any(v in {'нет соединения', 'ühendus puudub', 'no connection',
                     'соединение не защищено', 'ühendus pole turvaline', 'connection is not secure'}
               or v.startswith('net::err_') for v in values):
            return 'offline-or-connection-error-visible'
        webviews = [node for node in nodes if node.get('class') == 'android.webkit.WebView']
        if webviews:
            if any(child.get('text', '').strip() or child.get('content-desc', '').strip()
                   for node in webviews for child in node.iter('node') if child is not node):
                return 'webview-visible-with-accessibility-content'
            return 'webview-visible-content-unconfirmed'
        if any(node.get('package') == PACKAGE for node in nodes):
            return 'app-ui-visible-no-webview-confirmed'
        return 'app-window-not-confirmed'
    except (ValueError, ET.ParseError):
        return 'accessibility-unavailable'
    finally:
        adb('shell', 'rm', '-f', path, timeout=5, check=False)

def host_emulator_sockets():
    # Read only socket metadata. Do not capture unrelated runner traffic.
    raw = command(['ss', '-H', '-t', '-u', '-n', '-a', '-p'], timeout=5, check=False)
    count = 0
    protocols = Counter()
    for line in raw.splitlines():
        # Disposable runner has a single emulator; ss reports owner process names.
        if not re.search(r'users:\(\("(?:qemu-system[^"]*|emulator[^"]*)"', line):
            continue
        fields = line.split()
        if len(fields) < 6:
            continue
        peer = fields[5]
        if peer.endswith(':*') or peer.endswith(':0'):
            continue
        count += 1
        protocols[fields[0]] += 1
    return count, protocols

def start_guest_capture(path):
    available = adb('shell', 'command', '-v', 'tcpdump', timeout=5, check=False).strip()
    if not re.fullmatch(r'/(?:system|vendor|product|system_ext)/(?:bin|xbin)/tcpdump', available):
        return None, None, 'stock-tcpdump-unavailable'
    if adb('shell', 'pidof', 'tcpdump', timeout=5, check=False).strip():
        return None, None, 'stock-tcpdump-already-running'
    # Capture all guest interfaces directly, with truncated snap length; raw
    # binary stream is never decoded into public log output or uploaded.
    with open(path, 'wb') as out:
        proc = subprocess.Popen(ADB + ['exec-out', available, '-i', 'any', '-s', '128', '-U', '-w', '-'],
                                stdout=out, stderr=subprocess.DEVNULL)
    time.sleep(2)
    pids = adb('shell', 'pidof', 'tcpdump', timeout=5, check=False).strip()
    if proc.poll() is not None or not re.fullmatch(r'\d+', pids):
        if proc.poll() is None:
            proc.terminate()
            proc.wait(timeout=5)
        return None, None, 'stock-tcpdump-start-failed'
    return proc, pids, 'stock-tcpdump-started'

def stop_guest_capture(proc, pid):
    if proc is None:
        return
    # Stop only the capture process started on this fresh guest.
    if proc.poll() is None:
        current = adb('shell', 'pidof', 'tcpdump', timeout=5, check=False).split()
        if pid in current:
            adb('shell', 'kill', '-INT', pid, timeout=5, check=False)
        try:
            proc.wait(timeout=8)
        except subprocess.TimeoutExpired:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()

def socket_stage_summary(stages, snapshots, app_uid):
    for name, begin, end in stages:
        selected = [(stamp, sample, host) for stamp, sample, host in snapshots if begin <= stamp < end]
        app = set()
        isolated = set()
        other = set()
        app_states = Counter()
        route_samples = 0
        host_max = 0
        host_protocols = Counter()
        first_interfaces = {}
        last_interfaces = {}
        for _, (records, _, _, _, interfaces, route), (host_count, protocols) in selected:
            route_samples += bool(route)
            host_max = max(host_max, host_count)
            for proto, count in protocols.items():
                host_protocols[proto] = max(host_protocols[proto], count)
            for iface, counters in interfaces.items():
                first_interfaces.setdefault(iface, counters)
                last_interfaces[iface] = counters
            for record in records:
                key = (record.protocol, record.local_ip, record.local_port,
                       record.remote_ip, record.remote_port)
                if record.uid == app_uid:
                    app.add(key)
                    app_states[record.state] += 1
                elif isolated_uid(record.uid):
                    isolated.add((record.uid, key))
                else:
                    other.add((record.uid, key))
        delta_rx = sum(max(0, last_interfaces[k][0]-v[0]) for k,v in first_interfaces.items())
        delta_tx = sum(max(0, last_interfaces[k][1]-v[1]) for k,v in first_interfaces.items())
        print(f'{name}: independent socket/interface evidence: samples={len(selected)}; '
              f'default-route samples={route_samples}; non-loopback interfaces={len(first_interfaces)}; '
              f'RX packet delta={delta_rx}; TX packet delta={delta_tx}; '
              f'app-UID connected tuples={len(app)}; isolated-UID unassigned tuples={len(isolated)}; '
              f'other-UID connected tuples={len(other)}; '
              f'host emulator connected-socket peak={host_max}.')
        print('  app socket state sample counts: ' + ', '.join(
            f'{key}={value}' for key,value in sorted(app_states.items()) if re.fullmatch(r'[0-9A-Fa-f]{2}',key)))
        print('  host emulator protocol socket peaks: ' + ', '.join(
            f'{key}={value}' for key,value in sorted(host_protocols.items()) if key in {'tcp','udp'}))

def decode_capture(path, label, stages, addresses, observations, app_uid, time_offset=0):
    if not Path(path).is_file() or Path(path).stat().st_size <= 24:
        print(f'{label}: capture unavailable or empty')
        return None
    tshark = ['tshark', '-n', '-r', path, '-T', 'fields', '-E', 'occurrence=f']
    for field in FIELDS:
        tshark += ['-e', field]
    with subprocess.Popen(tshark, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                          text=True, errors='replace') as capture:
        summaries = capture_summary(capture.stdout, stages, addresses, observations, app_uid, time_offset)
        if capture.wait() != 0:
            print(f'{label}: packet capture decoding failed')
            return None
    print(f'{label}: sanitized capture summary (not combined with other captures).')
    print_summary(summaries, stages)
    return summaries

def run_diagnostic(apk):
    import hashlib
    if hashlib.sha256(Path(apk).read_bytes()).hexdigest() != APK_SHA256:
        raise DiagnosticError('APK does not match the fixed signed candidate SHA-256')
    stop = threading.Event()
    snapshots = []
    stages = []
    app_uid = None
    foreground = False
    process_observed = False
    guest_capture, guest_capture_pid = None, None
    screens = []
    guest_clock_offset = 0
    with tempfile.TemporaryDirectory(prefix='leskov-network-') as scratch:
        os.chmod(scratch, 0o700)
        pcap = str(Path(scratch) / 'emulator-nic.pcap')
        direct_pcap = str(Path(scratch) / 'guest-all-interfaces.pcap')
        log = Path(scratch) / 'emulator.log'
        sdk = os.environ.get('ANDROID_HOME') or os.environ.get('ANDROID_SDK_ROOT')
        if not sdk:
            raise DiagnosticError('Android SDK location missing')
        with log.open('wb') as out:
            emulator = subprocess.Popen(
                [str(Path(sdk) / 'emulator' / 'emulator'), '-avd', 'leskov-diagnostic',
                 '-port', '5554', '-accel', 'on', '-no-window', '-no-audio', '-no-boot-anim',
                 '-no-snapshot', '-wipe-data', '-gpu', 'swiftshader_indirect', '-tcpdump', pcap],
                stdout=out, stderr=subprocess.STDOUT,
            )
        def sample():
            while not stop.is_set():
                before = time.time()
                raw = adb('shell', SNAPSHOT, timeout=8, check=False)
                after = time.time()
                if raw:
                    snapshots.append(((before+after)/2, parse_snapshot(raw), host_emulator_sockets()))
                stop.wait(0.7)
        thread = threading.Thread(target=sample, daemon=True)
        started = False
        try:
            wait_boot(emulator)
            adb('root', timeout=30)
            adb('wait-for-device', timeout=60)
            if adb('shell', 'id', '-u').strip() != '0':
                raise DiagnosticError('Guest root unavailable; cannot validate socket UID correlation')
            # Unlock the empty emulator; do not grant any app permission or sign in.
            adb('shell', 'input', 'keyevent', '82')
            time.sleep(15)
            clock_before = time.time()
            guest_epoch = adb('shell', 'date', '+%s', timeout=5, check=False).strip()
            clock_after = time.time()
            if re.fullmatch(r'\d{10}', guest_epoch):
                guest_clock_offset = (clock_before + clock_after)/2 - int(guest_epoch)
                print(f'Guest capture clock correction (seconds, approximate): {guest_clock_offset:.1f}.', flush=True)
            else:
                print('Guest clock offset unavailable; exact capture timing may be incomplete.', flush=True)
            guest_capture, guest_capture_pid, capture_status = start_guest_capture(direct_pcap)
            print(f'Guest native all-interface capture: {capture_status}.', flush=True)
            print(f'Pre-install passive Android connectivity: {passive_status()}.', flush=True)
            thread.start()
            started = True
            start = time.time()
            time.sleep(30)
            end = time.time()
            stages.append(('pre-install baseline', start, end))
            print('Fresh emulator baseline captured.', flush=True)
            start = end
            result = adb('install', apk, timeout=120)
            if 'Success' not in result:
                raise DiagnosticError('Exact candidate did not install')
            listing = adb('shell', 'cmd', 'package', 'list', 'packages', '-U', PACKAGE)
            match = re.search(r'^package:' + re.escape(PACKAGE) + r'\s+uid:(\d+)\s*$', listing, re.M)
            if not match:
                raise DiagnosticError('Cannot identify installed package UID')
            app_uid = int(match.group(1))
            time.sleep(12)
            end = time.time()
            stages.append(('install / system app-link verification', start, end))
            print('Exact signed APK installed successfully; package UID established.', flush=True)
            start = end
            activity = adb('shell', 'cmd', 'package', 'resolve-activity', '--brief',
                           '-a', 'android.intent.action.MAIN', '-c', 'android.intent.category.LAUNCHER', '-p', PACKAGE)
            component = activity.strip().splitlines()[-1].strip()
            if not re.fullmatch(re.escape(PACKAGE) + r'/[A-Za-z0-9_.$]+', component):
                raise DiagnosticError('Cannot resolve verified package launcher component')
            result = adb('shell', 'am', 'start', '-W', '-n', component, timeout=60)
            if 'Status: ok' not in result:
                raise DiagnosticError('Launcher did not report successful start')
            time.sleep(20)
            activity_state = adb('shell', 'dumpsys', 'activity', 'activities', timeout=10, check=False)
            foreground = any(PACKAGE in line and ('ResumedActivity' in line or 'topResumedActivity' in line)
                             for line in activity_state.splitlines())
            process_observed = bool(adb('shell', 'pidof', PACKAGE, timeout=5, check=False).strip())
            screens.append(passive_screen())
            print(f'Launch passive screen: {screens[-1]}; connectivity: {passive_status()}.', flush=True)
            time.sleep(55)
            screens.append(passive_screen())
            print(f'Late passive screen: {screens[-1]}; connectivity: {passive_status()}.', flush=True)
            end = time.time()
            stages.append(('normal anonymous launcher / idle', start, end))
            print('Normal launcher invoked; no login, grants, or synthetic network requests.', flush=True)
            adb('shell', 'am', 'force-stop', PACKAGE)
            start = time.time()
            time.sleep(30)
            end = time.time()
            stages.append(('post-force-stop baseline', start, end))
        finally:
            stop.set()
            if started:
                thread.join(timeout=12)
            stop_guest_capture(guest_capture, guest_capture_pid)
            adb('emu', 'kill', timeout=10, check=False)
            try:
                emulator.wait(timeout=20)
            except subprocess.TimeoutExpired:
                emulator.terminate()
                try:
                    emulator.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    emulator.kill()
                    emulator.wait()
        observations = defaultdict(list)
        addresses = set()
        table_counts = Counter()
        processes_seen = set()
        for stamp, (records, addrs, tables, processes, _, _), _host in snapshots:
            addresses.update(addrs)
            table_counts.update(tables)
            processes_seen.update(processes)
            for record in records:
                key = (record.protocol, record.local_port, record.remote_ip, record.remote_port)
                observations[key].append((stamp, record))
        print(f'Guest socket sampling: {len(snapshots)} snapshots; TCP={table_counts["tcp"]}; '
              f'TCP6={table_counts["tcp6"]}; UDP={table_counts["udp"]}; UDP6={table_counts["udp6"]}; '
              f'app-named processes seen={len(processes_seen)}.')
        print(f'App launcher process observed: {process_observed}; foreground confirmed: {foreground}.')
        if not addresses:
            raise DiagnosticError('No guest IP addresses observed; cannot isolate guest outbound packets')
        if any(not table_counts[k] for k in TABLES):
            raise DiagnosticError('One or more guest TCP/UDP socket tables were unreadable')
        socket_stage_summary(stages, snapshots, app_uid)
        direct_summary = decode_capture(direct_pcap, 'Guest native all-interface capture', stages, addresses, observations, app_uid, guest_clock_offset)
        emulator_summary = decode_capture(pcap, 'Emulator virtual NIC capture', stages, addresses, observations, app_uid)
        usable = [x for x in (direct_summary, emulator_summary) if x is not None]
        if not usable:
            raise DiagnosticError('No decodable guest packet capture; observation incomplete')
        print('Scope: observed IP packets only; no payloads, private URLs, DNS names or raw captures published.')
        print('Correlation uses exact socket tuple and timing, not definitive process identity; short-lived, '
              'unconnected UDP, shared/system or isolated WebView sockets may remain unattributed. '
            'Isolated UIDs are reported separately but not assigned to LESKOV without evidence.')
        print('These observations are not an antivirus verdict, an IDS reproduction, or a full security audit. '
              'No observed pattern can overturn the original sandbox finding on its own.')
        if not process_observed or not foreground:
            raise DiagnosticError('Guest launcher visibility/process was not confirmed; observation incomplete')
        if not any(sum(sum(v['packets'].values()) for v in rows.values()) for rows in usable):
            raise DiagnosticError('No outbound IP packets decoded in measured stages; observation incomplete')
        if not any(rows['normal anonymous launcher / idle']['app_public_packets'] for rows in usable):
            raise DiagnosticError('No app-UID-correlated public unicast TCP/UDP egress in either capture; network observation incomplete')
        if screens and all(status == 'offline-or-connection-error-visible' for status in screens):
            raise DiagnosticError('Only offline/connection-error screen observed; normal web flow not established')
        print('PASS: exact signed candidate installed, launched, and observed with app-UID socket correlation.')

class ParserTests(unittest.TestCase):
    def test_proc_ipv4_and_ipv6(self):
        self.assertEqual(decode_proc_address('0F02000A:ABCD', False), ('10.0.2.15', 43981))
        self.assertEqual(decode_proc_address('0000000000000000FFFF00005D212168:01BB', True), ('104.33.33.93', 443))
    def test_proc_snapshot(self):
        raw = '''@tcp
 sl local_address rem_address st tx_queue rx_queue tr tm->when retrnsmt uid timeout inode
 0: 0F02000A:ABCD 5D210168:01BB 01 00000000:00000000 00:00000000 00000000 10123 0 42
@udp
 sl local_address rem_address st
 1: 00000000:BEEF 00000000:0000 07 0 0 0 10123 0 43
@tcp6
@unavailable
@addresses
3: wlan0 inet 10.0.2.15/24 scope global wlan0
@processes
u0_a123 42 com.aistudio.leskov.musix
'''
        records, addresses, tables, processes, interfaces, route = parse_snapshot(raw)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].uid, 10123)
        self.assertEqual(addresses, {'10.0.2.15'})
        self.assertEqual(tables, {'tcp', 'udp'})
        self.assertEqual(processes, {PACKAGE})
        self.assertEqual(interfaces, {})
        self.assertFalse(route)
        self.assertEqual(records[0].state, '01')
    def test_packet_and_correlation(self):
        line = '\t'.join(['100.0', '10.0.2.15', '', TARGET, '', '6', '', '43981', '443', '1', '0', '', ''])
        packet = parse_packet(line)
        self.assertTrue(packet.syn)
        record = SocketRecord(6, '10.0.2.15', 43981, TARGET, 443, 10123)
        key = (6, 43981, TARGET, 443)
        self.assertEqual(matching_uid(packet, {key: [(101., record)]}, 10123), 'app-uid-correlated')
        self.assertEqual(matching_uid(packet, {key: [(110., record)]}, 10123), 'unattributed')
        self.assertEqual(matching_uid(packet, {key: [(101., record)]}, 10124), 'other-uid-correlated')
        stats = capture_summary([line, line], [('app', 99, 102)], {'10.0.2.15'}, {key: [(101., record)]}, 10123)
        self.assertEqual(len(stats['app']['syn_tuples']), 1)
        self.assertEqual(stats['app']['packets'][6], 2)
        self.assertEqual(stats['app']['ownership']['app-uid-correlated'], 2)
        self.assertEqual(stats['app']['target'][(6, 443, 'app-uid-correlated')], 2)
        self.assertEqual(stats['app']['own_tcp_syn_ports_by_destination'][TARGET], {443})
        self.assertEqual(stats['app']['app_public_packets'], 2)
        self.assertEqual(stats['app']['capture_counts']['frames'], 2)
        self.assertEqual(stats['app']['capture_counts']['guest-source-matched'], 2)
        conflicting = SocketRecord(6, '10.0.2.15', 43981, TARGET, 443, 10124)
        self.assertEqual(matching_uid(packet, {key: [(101., record), (101., conflicting)]}, 10123), 'unattributed')
    def test_capture_filter_accounting(self):
        line = '\t'.join(['100','10.0.2.16','',TARGET,'','6','','43981','443','1','0','',''])
        incoming = '\t'.join(['100',TARGET,'','10.0.2.15','','6','','443','43981','0','1','',''])
        summary = capture_summary([line, incoming, '100\t'], [('app', 99, 102)], {'10.0.2.15'}, {}, 10123)['app']
        self.assertEqual(summary['capture_counts']['frames'], 3)
        self.assertEqual(summary['capture_counts']['neither-address-matched'], 1)
        self.assertEqual(summary['capture_counts']['guest-destination-only'], 1)
        self.assertEqual(summary['capture_counts']['non-IP-or-undecoded'], 1)
        self.assertEqual(summary['capture_counts']['guest-source-matched'], 0)
    def test_interfaces_and_isolated_uids(self):
        _, _, _, _, counters, route = parse_snapshot('@netdev\nwlan0: 100 8 0 0 0 0 0 0 200 9 0 0 0 0 0 0\nlo: 1 1 0 0 0 0 0 0 1 1 0 0 0 0 0 0\n@routes\ndefault via 10.0.2.2 dev wlan0\n')
        self.assertEqual(counters, {'wlan0': (8, 9)})
        self.assertTrue(route)
        record = SocketRecord(6,'10.0.2.15',43981,TARGET,443,99001)
        packet = Packet(100,'10.0.2.15',TARGET,6,43981,443,True)
        self.assertEqual(matching_uid(packet,{(6,43981,TARGET,443):[(100,record)]},10123),'isolated-uid-correlated-unassigned')
    def test_unmatched_and_invalid(self):
        self.assertIsNone(parse_packet('malformed'))
        self.assertEqual(capture_summary([], [('baseline', 0, 1)], {'10.0.2.15'}, {}, 10123)['baseline']['packets'], {})
    def test_udp_and_ipv6(self):
        line = '\t'.join(['100', '', '2001:db8::1', '', '2001:db8::2', '', '0', '', '', '', '', '9999', '443'])
        packet = parse_packet(line)
        self.assertEqual((packet.protocol, packet.destination_port), (17, 443))
        self.assertEqual(matching_uid(packet, {}, 10123), 'unattributed')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('apk', nargs='?')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ParserTests)
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    if not args.apk:
        parser.error('exact signed candidate APK required')
    try:
        run_diagnostic(args.apk)
    except DiagnosticError as error:
        print(f'DIAGNOSTIC INCOMPLETE: {error}')
        return 1
    except Exception as error:
        # Never allow subprocess or parsing exception text to leak raw guest data.
        print(f'DIAGNOSTIC INCOMPLETE: {type(error).__name__}')
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
