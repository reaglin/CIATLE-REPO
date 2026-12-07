# -*- coding: utf-8 -*-
"""Batch 281: send the base data (public offerings, title, credits, contact hours) for the guide of this batch.

    python scratchpad/b281_base.py            # dry run
    python scratchpad/b281_base.py --push     (run from Tools/)

Same as b280_base.py.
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
HOURS = {'MAS5957': 45, 'MUL4384': 30, 'MAS5937': 45, 'MAS7396': 45, 'MAS6318': 45, 'MAS6909': 45,
         'MAS4934': 45, 'MAS4904': 45, 'MAS5117': 45}
CREDITS = {'MAS5957': 3, 'MUL4384': 2, 'MAS5937': 3, 'MAS7396': 3, 'MAS6318': 3, 'MAS6909': 3,
           'MAS4934': 3, 'MAS4904': 3, 'MAS5117': 3}
TITLE = {'MAS5957': 'Study Abroad', 'MUL4384': 'Jazz/Pop Literature II', 'MAS5937': 'Special Topics',
         'MAS7396': 'Advanced Topics in Algebra 1', 'MAS6318': 'Advanced Algebra and Geometry',
         'MAS6909': 'Research Report', 'MAS4934': 'Topics in Algebra', 'MAS4904': 'Honors Directed Readings II',
         'MAS5117': 'Math for Machine Learning'}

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
