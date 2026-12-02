# -*- coding: utf-8 -*-
"""Batch 273: send the base data (public offerings, title, contact hours) for the guides of this batch.

    python scratchpad/b273_base.py            # dry run
    python scratchpad/b273_base.py --push     (run from Tools/)

Same as b272_base.py. Contact hours and credits from the guides. ETS2681C has no flat-file carrier (retired at Gulf
Coast), so it is sent with its title and hours only and replaceOfferings false.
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
HOURS = {'ETI2411': 45, 'ETD2320': 45, 'ETS1531C': 60, 'ETI2542C': 60, 'ETS2550': 45, 'ETS1680C': 60,
         'ETS1681C': 60, 'ETS2681C': 60, 'ETS2424C': 60, 'ETM1401C': 75, 'ETD2320C': 60}
CREDITS = {k: 3 for k in HOURS}
TITLE = {'ETI2411': 'Manufacturing Process', 'ETD2320': 'Computer Aided Drafting I (AutoCAD)',
         'ETS1531C': 'Human Machine Interface and Systems Graphics',
         'ETI2542C': 'Industry 4.0 and Automation Control with PLCs', 'ETS2550': 'SCADA Systems',
         'ETS1680C': 'Mechatronics I', 'ETS1681C': 'Mechatronics II', 'ETS2681C': 'Mechatronics II (retired)',
         'ETS2424C': 'Electro-Mechanical Systems (Biomedical Equipment)', 'ETM1401C': 'Mechanical Drive Systems',
         'ETD2320C': 'Computer Aided Drafting I (AutoCAD) with Lab'}

courses = lm.build(set(HOURS))
got = {c['courseId'] for c in courses}
for cid in sorted(set(HOURS) - got):
    courses.append({'courseId': cid, 'title': TITLE[cid], 'replaceOfferings': False})
for c in courses:
    cid = c['courseId']
    seen, uniq = set(), []
    for o in c.get('offerings') or []:
        if o['institution'] not in seen:
            seen.add(o['institution'])
            uniq.append(o)
    if 'offerings' in c:
        c['offerings'] = uniq
    c['contactHours'] = HOURS[cid]
    c['title'] = TITLE[cid]
    c['creditHours'] = CREDITS[cid]
for c in courses:
    print('##', c['courseId'], '|', c['title'], '|', c.get('stateTitle'), '|', c.get('creditHours'),
          c.get('contactHours'), '|', len(c.get('offerings') or []), 'offerings', '| replace', c.get('replaceOfferings'))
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
