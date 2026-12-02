# -*- coding: utf-8 -*-
"""Batch 272: send the base data (public offerings, title, contact hours) for the seven guides of this batch.

    python scratchpad/b272_base.py            # dry run
    python scratchpad/b272_base.py --push     (run from Tools/)

Same as b271_base.py. Contact hours from the guides.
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
HOURS = {'ETI1701': 45, 'ETD1320': 45, 'ETD2371': 45, 'ETI1843': 45, 'ETS1511': 45, 'ETI1701C': 60, 'ETI1843C': 60}
TITLE = {'ETI1701': 'Industrial Safety', 'ETD1320': 'Introduction to CAD (AutoCAD)',
         'ETD2371': 'Additive Manufacturing (3D Printing)', 'ETI1843': 'Motors and Controls',
         'ETS1511': 'Motors and Controls', 'ETI1701C': 'Industrial Safety', 'ETI1843C': 'Motors and Controls'}

courses = lm.build(set(HOURS))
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
    c['creditHours'] = 3
for c in courses:
    print('##', c['courseId'], '|', c['title'], '|', c.get('stateTitle'), '|', c.get('creditHours'),
          c.get('contactHours'), '|', len(c.get('offerings') or []), 'offerings')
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
