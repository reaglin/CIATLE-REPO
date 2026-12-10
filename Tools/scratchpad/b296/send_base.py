# -*- coding: utf-8 -*-
"""Batch 296: send base data (stateTitle, contactHours, title, full public offerings) for the ten requested courses.
CTS2127 and CTS2371 titles fixed from title-cased acronyms ('(cissp)', '(cloud)'); CTS2311 titled after its one teaching carrier.

    python scratchpad/b296/send_base.py            # dry run
    python scratchpad/b296/send_base.py --push     (run from Tools/)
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

HOURS = {'CTS1314': 45, 'CTS2127': 45, 'CTS2301': 45, 'CTS2311': 45, 'CTS2371': 60, 'CTS2664': 45, 'CTS2940': 45, 'CTS4124': 45,
         'CTS0019': 150, 'CTS0021': 150}
IDS = list(HOURS)
TITLES = {'CTS1314': 'Network Defense and Countermeasures',
          'CTS2127': 'Certified Information Systems Security Professional (CISSP)',
          'CTS2301': 'Linux Fundamentals', 'CTS2311': 'Linux Security',
          'CTS2371': 'Virtual Infrastructure: Deployment, Security, and Analysis (Cloud)',
          'CTS2664': 'Router and Switch Security', 'CTS2940': 'Cybersecurity Capstone',
          'CTS4124': 'Threat Detection and Mitigation', 'CTS0019': 'Information Security Manager', 'CTS0021': 'Data Security Specialist'}
CREDITS = {'CTS2311': 3, 'CTS2371': 4, 'CTS2664': 3, 'CTS0019': 0, 'CTS0021': 0}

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
    if cid in CREDITS:
        c['creditHours'] = CREDITS[cid]
    print('%-8s %-45s state=%-45s cr %s hrs %s %s' % (cid, c['title'][:45], (c.get('stateTitle') or '')[:45], c['creditHours'],
                                                    c['contactHours'], [(o['institution'], o.get('credits'), o.get('clockHours'))
                                                                        for o in c['offerings']]))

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
