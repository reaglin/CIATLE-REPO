# -*- coding: utf-8 -*-
"""Batch 276: send the base data (public offerings, title, credits, contact hours) for the guides of this batch.

    python scratchpad/b276_base.py            # dry run
    python scratchpad/b276_base.py --push     (run from Tools/)

Same as b275_base.py.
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
HOURS = {'ESI3221': 45, 'ESI4230': 45, 'ETI2626': 45, 'ETI2610C': 64, 'ETI1181': 30, 'ETI1181C': 60, 'EIN4170': 45,
         'EIN4173': 45, 'ETI2170': 45, 'ETI1121': 45}
CREDITS = {k: 3 for k in HOURS}
CREDITS.update({'ETI2610C': 4, 'ETI1181': 2})
TITLE = {'ESI3221': 'Quality Control', 'ESI4230': 'Reliability Engineering', 'ETI2626': 'Six Sigma Capstone Project',
         'ETI2610C': 'Principles of Six Sigma', 'ETI1181': 'Quality Systems and Workplace Dynamics',
         'ETI1181C': 'Quality Systems and Workplace Dynamics', 'EIN4170': 'Introduction to Total Quality Management',
         'EIN4173': 'Quality Management Systems', 'ETI2170': 'Quality Assurance and Regulatory Affairs',
         'ETI1121': 'Introduction to Non-Destructive Testing (NDT)'}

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
