# -*- coding: utf-8 -*-
"""Batch 277: send the base data (public offerings, title, credits, contact hours) for the guides of this batch.

    python scratchpad/b277_base.py            # dry run
    python scratchpad/b277_base.py --push     (run from Tools/)

Same as b276_base.py.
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
HOURS = {'ETI2619': 45, 'ETS2633C': 60, 'MAS1305': 45, 'MAS2103': 45, 'MAS4156': 45, 'MAS5331': 45, 'MAS6333': 45,
         'MAS2930': 45, 'MAS4115': 45, 'ETD2340': 45}
CREDITS = {k: 3 for k in HOURS}
TITLE = {'ETI2619': 'Six Sigma Project Management', 'ETS2633C': 'Industrial Applications Using PLCs and Robotics',
         'MAS1305': 'Topics in Elementary Education Mathematics', 'MAS2103': 'Linear Algebra',
         'MAS4156': 'Vector Analysis', 'MAS5331': 'Algebraic Structures I', 'MAS6333': 'Commutative Algebra',
         'MAS2930': 'Special Topics in Algebra', 'MAS4115': 'Linear Algebra for Data Science',
         'ETD2340': 'Computer Aided Drafting II'}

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
    for o in c.get('offerings') or []:
        if cid == 'MAS2103' and o['institution'] == 'FAU':
            o['title'] = 'MATRIX THEORY'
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
