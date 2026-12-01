# -*- coding: utf-8 -*-
"""Batch 264: send the base data (offerings, contact hours) for the requested courses.

    python scratchpad/b264_base.py            # dry run
    python scratchpad/b264_base.py --push     (run from Tools/)

Same as b263_base.py. Contact hours from each guide.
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
IDS = [a for a in sys.argv[1:] if not a.startswith('--')] or [
    'COP3375', 'COP3410C', 'COP3415', 'COP4530', 'CTS2433', 'CTS2445', 'COP3703', 'CGS1540',
    'MAC1105', 'MAT1033']
HOURS = {'COP3375': 45, 'COP3410C': 60, 'COP3415': 45, 'COP4530': 45, 'CTS2433': 60, 'CTS2445': 60,
         'COP3703': 45, 'CGS1540': 45, 'MAC1105': 45, 'MAT1033': 45}
TITLE = {}
EXTRA = {}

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
    c['offerings'].sort(key=lambda o: 'HONORS' in (o.get('title') or '').upper())
    for o in c['offerings']:
        if o['institution'] not in seen:
            seen.add(o['institution'])
            uniq.append(o)
    for o in EXTRA.get(cid, []):
        if o['institution'] not in seen:
            uniq.append(o)
    c['offerings'] = uniq
    if cid in state:
        c['stateTitle'] = state[cid]
    if cid in HOURS:
        c['contactHours'] = HOURS[cid]
    if cid in TITLE:
        c['title'] = TITLE[cid]
    print('##', cid, '|', c['title'], '|', c.get('stateTitle'), '|', c['creditHours'], c.get('contactHours'))
    for o in c['offerings']:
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
