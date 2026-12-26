#!/usr/bin/env python3
"""Read-only network observation on a disposable Android emulator.

Only fixed-format aggregates reach public stdout. Raw emulator logs, packet capture,
Android address/socket records and subprocess diagnostics remain in temporary memory/files.
No account, permission grant, request injection, custom DNS, proxy or APK changes.
"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import ipaddress
import os
from pathlib import Path
import re
import socket
import struct
import subprocess
import tempfile
import threading
import time
import unittest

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
                    sockets.append(SocketRecord(TABLES[section], local, lp, remote, rp, uid))
            except (ValueError, OSError):
                continue
        elif section == 'addresses':
            for match in re.finditer(r'\binet6?\s+([0-9a-fA-F:.]+)/\d+', line):
                try:
                    addresses.add(normalized(match.group(1)))
                except ValueError:
                    pass
        elif section == 'processes':
            parts = line.split()
            if len(parts) == 3 and (parts[2] == PACKAGE or parts[2].startswith(PACKAGE + ':')):
                package_processes.add(parts[2])
    return sockets, addresses, observed, package_processes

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
        return 'other-uid-correlated'
    return 'unattributed'

def capture_summary(lines, stages, addresses, observations, app_uid):
    summaries = defaultdict(lambda: {
        'packets': Counter(), 'ports': defaultdict(set),
        'destinations': set(), 'syn_tuples': set(),
        'target': Counter(), 'ownership': Counter(), 'own_flows': set(),
        'own_destination_ports': defaultdict(set),
        'protocols_by_destination': defaultdict(set), 'tcp_syn_ports_by_destination': defaultdict(set),
        'own_protocols_by_destination': defaultdict(set), 'own_tcp_syn_ports_by_destination': defaultdict(set),
    })
    for line in lines:
        packet = parse_packet(line)
        if packet is None or packet.source not in addresses:
            continue
        stage = next((name for name, begin, end in stages if begin <= packet.timestamp < end), None)
        if stage is None:
            continue
        result = summaries[stage]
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
        if not count:
            print('  no outbound IP packets observed in this stage')
        print('  protocol counts (IP numbers): ' + ', '.join(
            f'{key}={value}' for key, value in sorted(result['packets'].items())))
        for proto, ports in sorted(result['ports'].items()):
            print(f'  protocol {proto}: distinct destination ports={len(ports)} [{bounded_ports(ports)}]')
        print('  packet/socket correlation: ' + ', '.join(
            f'{key}={value}' for key, value in sorted(result['ownership'].items())))
        print(f'  distinct app-UID-correlated transport tuples={len(result["own_flows"])}')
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
    with tempfile.TemporaryDirectory(prefix='leskov-network-') as scratch:
        os.chmod(scratch, 0o700)
        pcap = str(Path(scratch) / 'guest.pcap')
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
                    snapshots.append(((before+after)/2, parse_snapshot(raw)))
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
            time.sleep(70)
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
        if not Path(pcap).is_file() or Path(pcap).stat().st_size <= 24:
            raise DiagnosticError('No guest packet capture generated')
        observations = defaultdict(list)
        addresses = set()
        table_counts = Counter()
        processes_seen = set()
        for stamp, (records, addrs, tables, processes) in snapshots:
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
        tshark = ['tshark', '-n', '-r', pcap, '-T', 'fields', '-E', 'occurrence=f']
        for field in FIELDS:
            tshark += ['-e', field]
        with subprocess.Popen(tshark, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                              text=True, errors='replace') as capture:
            summaries = capture_summary(capture.stdout, stages, addresses, observations, app_uid)
            if capture.wait() != 0:
                raise DiagnosticError('Packet capture decoding failed')
        print_summary(summaries, stages)
        print('Scope: observed IP packets only; no payloads, private URLs, DNS names or raw captures published.')
        print('Correlation uses exact socket tuple and timing, not definitive process identity; short-lived, '
              'unconnected UDP, shared/system or isolated WebView sockets may remain unattributed.')
        print('These observations are not an antivirus verdict, an IDS reproduction, or a full security audit. '
              'No observed pattern can overturn the original sandbox finding on its own.')
        if not process_observed or not foreground:
            raise DiagnosticError('Guest launcher visibility/process was not confirmed; observation incomplete')
        if not sum(sum(s['packets'].values()) for s in summaries.values()):
            raise DiagnosticError('No outbound IP packets decoded in measured stages; observation incomplete')
        if not summaries['normal anonymous launcher / idle']['ownership']['app-uid-correlated']:
            raise DiagnosticError('No app-UID-correlated outbound packets; process attribution incomplete')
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
        records, addresses, tables, processes = parse_snapshot(raw)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].uid, 10123)
        self.assertEqual(addresses, {'10.0.2.15'})
        self.assertEqual(tables, {'tcp', 'udp'})
        self.assertEqual(processes, {PACKAGE})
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
        conflicting = SocketRecord(6, '10.0.2.15', 43981, TARGET, 443, 10124)
        self.assertEqual(matching_uid(packet, {key: [(101., record), (101., conflicting)]}, 10123), 'unattributed')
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
