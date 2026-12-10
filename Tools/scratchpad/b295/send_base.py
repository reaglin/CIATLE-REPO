# -*- coding: utf-8 -*-
"""Batch 295: send base data for the five requested courses (stateTitle, contactHours, full public offerings).
CTS2314C's site title was FSCJ's 'Offensive Security (advanced Penetration Testing)'; two of its three public carriers
and the statewide title say Network Defense and Countermeasures, so the course title is corrected.

    python scratchpad/b295/send_base.py            # dry run
    python scratchpad/b295/send_base.py --push     (run from Tools/)
"""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
import scns

scns.institution_map = lambda o=None: json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
import list_missing as lm  # noqa: E402

IDS = ['CTS1111', 'CTS1134C', 'CTS2106', 'CTS2314C', 'CTS2317']
HOURS = {'CTS1111': 45, 'CTS1134C': 60, 'CTS2106': 45, 'CTS2314C': 60, 'CTS2317': 45}
TITLES = {'CTS1111': 'Linux+', 'CTS1134C': 'Network+', 'CTS2106': 'UNIX/Linux Fundamentals',
          'CTS2314C': 'Network Defense and Countermeasures', 'CTS2317': 'Advanced Information Security'}
CREDITS = {'CTS1111': 3}  # three carriers at 2, 3, 4: keep the site's (and the guide's) 3 rather than the builder's first value
if '--second' in sys.argv:  # the five requests that arrived during the run; site titles kept
    IDS = ['CTS2318', 'CTS4348', 'CTS1106', 'CTS1111C', 'CET2880']
    HOURS = {'CTS2318': 45, 'CTS4348': 45, 'CTS1106': 45, 'CTS1111C': 64, 'CET2880': 45}
    TITLES = {'CTS2318': 'Information Security Risk Management', 'CTS4348': 'UNIX System Administration',
              'CTS1106': 'Fundamentals of UNIX', 'CTS1111C': 'Linux+', 'CET2880': 'Introduction to Computer Forensics'}
    CREDITS = {}

state = {}
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in IDS and r.get('state_title'):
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
    if cid in CREDITS:
        c['creditHours'] = CREDITS[cid]
    print('%-9s %-40s state=%-40s cr %s hrs %s %s' % (cid, c['title'][:40], c.get('stateTitle'), c['creditHours'],
                                                    c['contactHours'], [(o['institution'], o.get('credits')) for o in c['offerings']]))

if '--push' not in sys.argv:
    print('dry run')
    sys.exit(0)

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
