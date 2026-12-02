# -*- coding: utf-8 -*-
"""Batch 271: send the base data (offerings, contact hours) for ETS2676, ETS1633C, ETS1603 and ETS2604L, and the
title and hours of ETS1633 (no current carrier, so its offerings are left alone with replaceOfferings false).

    python scratchpad/b271_base.py            # dry run
    python scratchpad/b271_base.py --push     (run from Tools/)

Same as b270_base.py. Contact hours from the guides.
"""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
import scns

scns.institution_map = lambda o=None: json.load(io.open(os.path.join('scratchpad', 'inst_map.json'),
                                                        encoding='utf-8'))
import list_missing as lm  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
IDS = ['ETS2676', 'ETS1633C', 'ETS1603', 'ETS2604L']
HOURS = {'ETS2676': 45, 'ETS1633C': 60, 'ETS1603': 45, 'ETS2604L': 60}
TITLE = {'ETS2676': 'Introduction to Robotics', 'ETS1633C': 'Applied Robotics', 'ETS1603': 'Introduction to Robotics',
         'ETS2604L': 'Robotics Applications Lab (Capstone)'}

courses = lm.build(set(IDS))
for c in courses:
    cid = c['courseId']
    seen, uniq = set(), []
    for o in c['offerings']:
        if o['institution'] not in seen:
            seen.add(o['institution'])
            uniq.append(o)
    c['offerings'] = uniq
    c['contactHours'] = HOURS[cid]
    c['title'] = TITLE[cid]
courses.append({'courseId': 'ETS1633', 'title': 'Industrial Applications Using PLC and Robotics', 'creditHours': 3,
                'contactHours': 45, 'replaceOfferings': False, 'offerings': []})
for c in courses:
    print('##', c['courseId'], '|', c['title'], '|', c.get('stateTitle'), '|', c.get('creditHours'),
          c.get('contactHours'))
    for o in c.get('offerings') or []:
        print('     ', o.get('institution'), '|', o.get('title'), '|', o.get('credits'), '|', o.get('clockHours'))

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
print('HTTP', r.status_code, json.dumps({k: body.get('data', {}).get(k) for k in
                                         ('created', 'updated', 'unchanged', 'failed')}))
for res in (body.get('data') or {}).get('results', []):
    if res.get('outcome') == 'failed':
        print('  FAILED', res['courseId'], res.get('message'))
