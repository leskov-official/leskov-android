#!/usr/bin/env python3
"""Offline regression tests for Firebase preflight, dependency scan and backup policy."""
import copy
from pathlib import Path
import tempfile
import xml.etree.ElementTree as ET
from firebase_config import valid_config
from audit_dependencies import load_inventory, scan

root = Path(__file__).resolve().parents[1]
# Synthetic fixture, not a real key.
config = {'project_info': {'project_id': 'leskov-b3863', 'project_number': '123456789123'},
          'client': [{'client_info': {'mobilesdk_app_id': '1:123456789123:android:abc123',
                                      'android_client_info': {'package_name': 'com.aistudio.leskov.musix'}},
                      'api_key': [{'current_key': 'AIza'+'x'*35}]}]}
assert valid_config(config)
for target, key, value in [(('project_info',), 'project_id', 'wrong'),
                           (('project_info',), 'project_number', '123456789124'),
                           (('client', 0, 'client_info'), 'mobilesdk_app_id', 'wrong'),
                           (('client', 0, 'client_info', 'android_client_info'), 'package_name', 'wrong'),
                           (('client', 0, 'api_key', 0), 'current_key', 'FakeKeyForLeskov')]:
    bad = copy.deepcopy(config)
    node = bad
    for part in target: node = node[part]
    node[key] = value
    assert not valid_config(bad)
bad = copy.deepcopy(config)
bad['client'].append(copy.deepcopy(bad['client'][0]))
assert not valid_config(bad)
assert not valid_config({})
modules = [('group:artifact', '1.2.3')]
assert scan(modules, lambda q: {'results': [{}]}) == []
assert scan(modules, lambda q: {'results': [{'vulns': [{'id': 'TEST-1'}]}]}) == [{'module': 'group:artifact', 'version': '1.2.3', 'id': 'TEST-1'}]
assert scan(modules, lambda q: {'results': [{'vulns': [{'id': 'TEST-2'}]}]} if 'page_token' in q[0] else {'results': [{'next_page_token': 'next'}]})[0]['id'] == 'TEST-2'
try: scan(modules, lambda q: {'results': []})
except ValueError: pass
else: raise AssertionError('Incomplete scan accepted')
with tempfile.TemporaryDirectory() as d:
    f = Path(d)/'modules.tsv'; f.write_text('group:artifact\t1.2.3\n')
    assert load_inventory(f) == modules
    f.write_text('')
    try: load_inventory(f)
    except ValueError: pass
    else: raise AssertionError('Empty inventory accepted')
required = {'root','file','database','sharedpref','external','device_root','device_file','device_database','device_sharedpref'}
xml = root/'app/src/main/res/xml'
legacy = ET.parse(xml/'backup_rules.xml').getroot()
modern = ET.parse(xml/'data_extraction_rules.xml').getroot()
for rules in (legacy, modern.find('cloud-backup'), modern.find('device-transfer')):
    assert {e.attrib['domain'] for e in rules.findall('exclude') if e.attrib['path'] == '.'} == required
print('PASS Firebase config, OSV scanner and backup policy regressions (offline)')

# Exercise the actual inline Android request script without Firebase or network access.
# The same Kotlin interpolations are replaced with synthetic values only for this fixture.
import json
import re
import subprocess
import textwrap

manager = (root/'app/src/main/java/com/example/push/FcmTokenManager.kt').read_text()
match = re.search(r'val script = """\n(.*?)\n\s*"""\.trimIndent\(\)', manager, re.S)
assert match, 'FCM inline request script missing'
template = textwrap.dedent(match.group(1))

def fcm_script(action):
    values = {
        '${JSONObject.quote(requestId)}': json.dumps('fixture-id'),
        '${JSONObject.quote(action)}': json.dumps(action),
        '${JSONObject.quote(token)}': json.dumps('synthetic-device-token'),
        '${JSONObject.quote(language.code)}': json.dumps('en'),
        '${expectedUserId}': '42',
        '${action == "register"}': 'true' if action == 'register' else 'false',
    }
    script = template
    for placeholder, value in values.items():
        assert placeholder in script, 'Unexpected FCM request template'
        script = script.replace(placeholder, value)
    assert '${' not in script
    return script

node_fixture = r"""
const assert = require('node:assert/strict');
const vm = require('node:vm');
const [register, unregister] = JSON.parse(process.argv[1]);
const response = (status, data) => ({ status, ok: status >= 200 && status < 300, json: async () => data });
async function scenario(script, action, csrf, backend, expected, posts) {
    const requests = [], messages = [];
    const fetch = async (url, opts) => {
        requests.push({url, opts});
        return requests.length === 1 ? csrf : backend;
    };
    await vm.runInNewContext(script, {
        fetch, AbortController, setTimeout, clearTimeout, URLSearchParams, JSON,
        window: { LeskovFcmBridge: { postMessage: value => messages.push(JSON.parse(value)) }}
    });
    assert.equal(requests.length, posts + 1);
    assert.equal(requests[0].url, 'https://lesv.online/mobile_push.php?action=csrf');
    assert.equal(requests[0].opts.credentials, 'same-origin');
    assert.deepEqual(messages, [{id: 'fixture-id', status: expected}]);
    if (posts) {
        const {url, opts} = requests[1];
        assert.equal(url, 'https://lesv.online/mobile_push.php');
        assert.equal(opts.method, 'POST');
        assert.equal(opts.credentials, 'same-origin');
        assert.equal(opts.body.get('action'), action);
        assert.equal(opts.body.get('csrf_token'), 'fixture-csrf');
        assert.equal(opts.body.has('user_id'), false); // server session remains authoritative
        assert.equal(opts.body.get('token'), 'synthetic-device-token');
    }
}
const csrf = user_id => response(200, {ok:true, csrf:'fixture-csrf', user_id});
const accepted = response(200, {ok:true, delivery_ready:true});
const unconfigured = response(200, {ok:true, delivery_ready:false});
(async () => {
    await scenario(register, 'register', csrf(42), accepted, 'status:200', 1);
    await scenario(register, 'register', csrf(43), accepted, 'account_changed', 0);
    await scenario(register, 'register', csrf(undefined), accepted, 'account_changed', 0);
    await scenario(register, 'register', csrf('42'), accepted, 'account_changed', 0);
    await scenario(register, 'register', response(401, {}), accepted, 'csrf:401', 0);
    await scenario(register, 'register', response(200, {ok:true, csrf:''}), accepted, 'csrf_missing', 0);
    await scenario(register, 'register', csrf(42), unconfigured, 'server_unconfigured', 1);
    await scenario(unregister, 'unregister', csrf(42), unconfigured, 'status:200', 1);
    await scenario(unregister, 'unregister', csrf(43), accepted, 'account_changed', 0);
    console.log('PASS 9 FCM request identity and registration/unregister scenarios (offline)');
})().catch(error => { console.error(error); process.exitCode = 1; });
"""
subprocess.run(['node', '-e', node_fixture,
                json.dumps([fcm_script('register'), fcm_script('unregister')])], check=True)
