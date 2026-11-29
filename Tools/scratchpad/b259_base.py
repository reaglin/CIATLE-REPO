# -*- coding: utf-8 -*-
"""Batch 259: send the base data (offerings, contact hours) for the five requested courses.

    python scratchpad/b259_base.py            # dry run
    python scratchpad/b259_base.py --push     (run from Tools/)

Same as b258_base.py; contact hours from each published guide.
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

IDS = [a for a in sys.argv[1:] if not a.startswith('--')] or ['PCB3703', 'BSC1005', 'PHY2060', 'PHY2061', 'PHY3101']
HOURS = {'PCB3703': 45, 'BSC1005': 45, 'PHY2060': 45, 'PHY2061': 45, 'PHY3101': 45}

state = {}
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in IDS and r.get('state_title'):
        st = r['state_title'].strip()
        for tag in ('(U)', '(G)', '(L)'):
            if st.endswith(tag):
                st = st[:-len(tag)].strip()
        state[c] = st

courses = lm.build(set(IDS))
for c in courses:
    cid = c['courseId']
    seen, uniq = set(), []
    # prefer the standard section's title over an honors section's
    c['offerings'].sort(key=lambda o: 'HONORS' in (o.get('title') or '').upper())
    for o in c['offerings']:
        if o['institution'] not in seen:
            seen.add(o['institution'])
            uniq.append(o)
    c['offerings'] = uniq
    if cid in state:
        c['stateTitle'] = state[cid]
    if cid in HOURS:
        c['contactHours'] = HOURS[cid]
    print(cid, '|', c['title'], '|', c.get('stateTitle'), '|', c['creditHours'], c['contactHours'])
    for o in c['offerings']:
        print('    ', o['institution'], '|', o.get('title'), '|', o.get('credits'), '|', o.get('clockHours'))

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
