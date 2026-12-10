# -*- coding: utf-8 -*-
"""Batch 299: send base data (stateTitle, contactHours, title, full public offerings) for the ten requested courses.

    python scratchpad/b299/send_base.py            # dry run
    python scratchpad/b299/send_base.py --push     (run from Tools/)
"""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
sys.stdout.reconfigure(encoding='utf-8')
import scns  # noqa: E402

scns.institution_map = lambda o=None: json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
import list_missing as lm  # noqa: E402

HOURS = {'CET2894C': 60, 'CET4885': 45, 'CET6882': 45, 'CTS1106C': 60, 'CTS1132C': 60, 'CTS1321': 45, 'CTS1387': 45,
         'CTS1387C': 60, 'CTS2106C': 60, 'CTS2301C': 60}
IDS = list(HOURS)
TITLES = {'CET2894C': 'Projects in Cyber Security: Capstone Course', 'CET4885': 'Digital Forensics for Information Security',
          'CET6882': 'Network Performance Monitoring and Security', 'CTS1106C': 'Introduction to UNIX',
          'CTS1132C': 'Operating Systems and Security', 'CTS1321': 'Linux Networking and System Administration',
          'CTS1387': 'Introduction to Linux', 'CTS1387C': 'Linux/UNIX Fundamentals', 'CTS2106C': 'Linux+',
          'CTS2301C': 'Linux Administration I'}

state = {}
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in IDS and r.get('state_title') and r.get('status') == 'A':
        state[c] = r['state_title'].strip()

courses = lm.build(set(IDS))
for c in courses:
    cid = c['courseId']
    seen, uniq = set(), []
    for o in c['offerings']:
        if o['institution'] not in seen:
            seen.add(o['institution'])
            uniq.append(o)
    c['offerings'] = uniq
    c['stateTitle'] = state.get(cid)
    c['contactHours'] = HOURS[cid]
    c['title'] = TITLES[cid]
    print('%-8s %-40s state=%-40s cr %s hrs %s %s' % (cid, c['title'][:40], (c.get('stateTitle') or '')[:40], c['creditHours'],
                                                    c['contactHours'], [(o['institution'], o.get('credits')) for o in c['offerings']]))

if '--push' not in sys.argv:
    print('dry run')
    sys.exit(0)

for line in io.open('.env', encoding='utf-8'):
    k, _, v = line.strip().partition('=')
    if k and not k.startswith('#') and k not in os.environ:
        os.environ[k] = v.strip().strip('"').strip("'")
s = lm.requests.Session()
tok = s.post('%s/api/v1/auth/login' % lm.BASE, json={'email': os.environ['REPO_ADMIN_EMAIL'],
                                                     'password': os.environ['REPO_ADMIN_PASSWORD']}, timeout=20)
tok.raise_for_status()
h = {'Authorization': 'Bearer %s' % tok.json()['data']['accessToken']}
r = s.post('%s/api/v1/courses/batch' % lm.BASE, json={'courses': courses}, headers=h, timeout=120)
body = r.json()
print('HTTP', r.status_code, json.dumps({k: body.get('data', {}).get(k) for k in ('created', 'updated', 'unchanged', 'failed')}))
for res in (body.get('data') or {}).get('results', []):
    if res.get('outcome') == 'failed':
        print('  FAILED', res['courseId'], res.get('message'))
