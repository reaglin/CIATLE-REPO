# -*- coding: utf-8 -*-
"""Batch 270: send the base data (offerings, contact hours) for ETS2604, ETS2527, ETI1420, ETI1710 and ETI1420C.

    python scratchpad/b270_base.py            # dry run
    python scratchpad/b270_base.py --push     (run from Tools/)

Same as b269_base.py. Contact hours from the guides. Public carriers only (Keiser's 4-credit ETI1420C is left out).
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
DEFAULT = ['ETS2604', 'ETS2527', 'ETI1420', 'ETI1710', 'ETI1420C']
IDS = [a for a in sys.argv[1:] if not a.startswith('--')] or DEFAULT
HOURS = {'ETS2604': 45, 'ETS2527': 45, 'ETI1420': 45, 'ETI1710': 45, 'ETI1420C': 60}
TITLE = {'ETS2604': 'Robotics Applications', 'ETS2527': 'Electromechanical Components and Mechanisms',
         'ETI1420': 'Manufacturing Processes and Materials', 'ETI1710': 'Occupational Safety',
         'ETI1420C': 'Manufacturing Processes and Materials'}

state = {}
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in IDS and r.get('state_title'):
        st = r['state_title'].strip()
        for tag in ('(U)', '(G)', '(L)', '(GE CORE)'):
            if st.endswith(tag):
                st = st[:-len(tag)].strip()
        state[c] = st

courses = lm.build(set(IDS))
for c in courses:
    cid = c['courseId']
    seen, uniq = set(), []
    for o in c['offerings']:
        if o['institution'] not in seen:
            seen.add(o['institution'])
            uniq.append(o)
    c['offerings'] = uniq
    if cid in state:
        c['stateTitle'] = state[cid]
    if cid in HOURS:
        c['contactHours'] = HOURS[cid]
    if cid in TITLE:
        c['title'] = TITLE[cid]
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
