# -*- coding: utf-8 -*-
"""Batch 275: send the base data (public offerings, title, credits, contact hours) for the guides of this batch.

    python scratchpad/b275_base.py            # dry run
    python scratchpad/b275_base.py --push     (run from Tools/)

Same as b274_base.py. ETI1180C has only a private carrier (Keiser), so lm.build may return no public offerings.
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
HOURS = {'ETI1720C': 45, 'ETI1700': 45, 'ETI2420': 45, 'EIN4451': 45, 'ETI1100': 45, 'ETI1117': 45, 'ETI2110C': 60,
         'ETI2111C': 80, 'ETI3173C': 45, 'ETI1180C': 80}
CREDITS = {k: 3 for k in HOURS}
CREDITS.update({'ETI2111C': 4, 'ETI1180C': 4})
TITLE = {'ETI1720C': 'Industrial Safety', 'ETI1700': 'Industrial Safety', 'ETI2420': 'Manufacturing Processes and '
         'Materials', 'EIN4451': 'Lean Production Systems', 'ETI1100': 'Statistical Process Control',
         'ETI1117': 'Introduction to Quality Control', 'ETI2110C': 'Quality Assurance I', 'ETI2111C': 'Quality '
         'Assurance II', 'ETI3173C': 'Applied Manufacturing Quality Assurance and Quality Control',
         'ETI1180C': 'Reliability and Failure Analysis'}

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
