# -*- coding: utf-8 -*-
"""Batch 302: send base data (stateTitle, contactHours, title, full public offerings) for the requested courses and EEE3308C.

    python scratchpad/b302/send_base.py            # dry run
    python scratchpad/b302/send_base.py --push     (run from Tools/)
"""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
sys.stdout.reconfigure(encoding='utf-8')
import scns  # noqa: E402

scns.institution_map = lambda o=None: json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
import list_missing as lm  # noqa: E402

HOURS = {'EEL4248': 45, 'EEE3308': 45, 'PCB3090': 45, 'EEE3308C': 75}
IDS = list(HOURS)
TITLES = {'EEL4248': 'Fundamentals of RF and Power Electronic Devices', 'EEE3308': 'Electronic Circuits',
          'PCB3090': 'Conducting Science with Integrity', 'EEE3308C': 'Electronic Circuits 1'}

state = {}
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in IDS and r.get('state_title') and r.get('status') == 'A':
        state[c] = r['state_title'].strip()

courses = lm.build(set(IDS))
for c in courses:
    cid = c['courseId']
    seen, uniq = set(), []
    for o in c['offerings']:
        if o['institution'] not in seen:
            seen.add(o['institution'])
            uniq.append(o)
    c['offerings'] = uniq
    c['stateTitle'] = state.get(cid)
    c['contactHours'] = HOURS[cid]
    c['title'] = TITLES[cid]
    print('%-8s %-40s state=%-40s cr %s hrs %s %s' % (cid, c['title'][:40], (c.get('stateTitle') or '')[:40], c['creditHours'],
                                                    c['contactHours'], [(o['institution'], o.get('title'), o.get('credits')) for o in c['offerings']]))

if '--push' not in sys.argv:
    print('dry run')
    sys.exit(0)

for line in io.open('.env', encoding='utf-8'):
    k, _, v = line.strip().partition('=')
    if k and not k.startswith('#') and k not in os.environ:
        os.environ[k] = v.strip().strip('"').strip("'")
s = lm.requests.Session()
tok = s.post('%s/api/v1/auth/login' % lm.BASE, json={'email': os.environ['REPO_ADMIN_EMAIL'],
                                                     'password': os.environ['REPO_ADMIN_PASSWORD']}, timeout=20)
tok.raise_for_status()
h = {'Authorization': 'Bearer %s' % tok.json()['data']['accessToken']}
r = s.post('%s/api/v1/courses/batch' % lm.BASE, json={'courses': courses}, headers=h, timeout=120)
body = r.json()
print('HTTP', r.status_code, json.dumps({k: body.get('data', {}).get(k) for k in ('created', 'updated', 'unchanged', 'failed')}))
for res in (body.get('data') or {}).get('results', []):
    if res.get('outcome') == 'failed':
        print('  FAILED', res['courseId'], res.get('message'))
