# -*- coding: utf-8 -*-
"""Batch 297: send base data (stateTitle, contactHours, title, full public offerings) for the ten requested courses.
CET1526C title fixed ('(linux+)' -> '(Linux+)', 'of' -> 'to', as Seminole State titles it).

    python scratchpad/b297/send_base.py            # dry run
    python scratchpad/b297/send_base.py --push     (run from Tools/)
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

HOURS = {'CTS0060': 150, 'CTS0085': 150, 'CTS0089': 150, 'CET4505': 45, 'CTS1102': 45, 'CET1526C': 60, 'CET2614C': 60, 'CET2661C': 60,
         'CET2662': 45, 'CET2664': 45}
IDS = list(HOURS)
TITLES = {'CTS0060': 'Software Security Specialist', 'CTS0085': 'Web Security Specialist', 'CTS0089': 'Information Security Administrator',
          'CET4505': 'Computer Operating Systems', 'CTS1102': 'Survey of Operating Systems Technologies',
          'CET1526C': 'Introduction to UNIX (Linux+)', 'CET2614C': 'Cisco CCNA Security', 'CET2661C': 'Computer and Network Security',
          'CET2662': 'Advances in Cybersecurity', 'CET2664': 'Encryption and Cryptography'}
CREDITS = {'CTS0060': 0, 'CTS0085': 0, 'CTS0089': 0}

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
    if cid in CREDITS:
        c['creditHours'] = CREDITS[cid]
    print('%-8s %-45s state=%-45s cr %s hrs %s %s' % (cid, c['title'][:45], (c.get('stateTitle') or '')[:45], c['creditHours'],
                                                    c['contactHours'], [(o['institution'], o.get('credits'), o.get('clockHours'))
                                                                        for o in c['offerings']]))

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
print('HTTP', r.status_code, json.dumps({k: body.get('data', {}).get(k) for k in ('created', 'updated', 'unchanged', 'failed')}))
for res in (body.get('data') or {}).get('results', []):
    if res.get('outcome') == 'failed':
        print('  FAILED', res['courseId'], res.get('message'))
