# -*- coding: utf-8 -*-
"""Batch 280: send the base data (public offerings, title, credits, contact hours) for the guide of this batch.

    python scratchpad/b280_base.py            # dry run
    python scratchpad/b280_base.py --push     (run from Tools/)

Same as b278_base.py.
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
HOURS = {'ENC6945': 45, 'ENC4950': 45, 'ENC3949': 15, 'ESC2930': 45, 'ENC4930': 45, 'ENC1133': 15,
         'ENC2905': 45, 'MAS3905': 45, 'MAS6933': 45, 'MAS4955': 45}
CREDITS = {'ENC6945': 3, 'ENC4950': 3, 'ENC3949': 1, 'ESC2930': 3, 'ENC4930': 3, 'ENC1133': 1,
           'ENC2905': 3, 'MAS3905': 3, 'MAS6933': 3, 'MAS4955': 3}
TITLE = {'ENC6945': 'Community Literacy Practicum', 'ENC4950': 'Capstone: Writing and Rhetoric',
         'ENC3949': 'Cooperative Education', 'ESC2930': 'Special Topics: Climate Change',
         'ENC4930': 'Advanced Topics in Composition', 'ENC1133': 'Library Research and Writing',
         'ENC2905': 'Independent Study', 'MAS3905': 'Directed Independent Study', 'MAS6933': 'Topics in Algebra',
         'MAS4955': 'Study Abroad'}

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
