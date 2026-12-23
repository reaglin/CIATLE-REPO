# -*- coding: utf-8 -*-
"""Batch 313: send base data (stateTitle, contactHours, title, public offerings) for the batch.

    python scratchpad/b313/send_base.py            # dry run
    python scratchpad/b313/send_base.py --push     (run from Tools/)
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

TITLES = {'CIS4200': 'Penetration Testing', 'CIS4253': 'Ethics for Information Technology',
          'CIS4365': 'Computer Security Policies and Disaster Preparedness', 'CIS4364': 'Intrusion Detection',
          'CIS4203': 'Principles and Practices of Digital Forensics Science', 'CIS2352': 'Ethical Hacking',
          'CIS2381': 'Foundations of Digital Forensics', 'CIS1531': 'Introduction to Secure Scripting',
          'CIS2350': 'Cybersecurity Analysis (CySA+)', 'CIS2772': 'Cybersecurity Operations Fundamentals'}

# One pass over the flat file: keep only this batch's rows, and let lm.build read those.
keep = [r for r in scns.parse_flatfile(lm.FLAT) if lm.cid_of(r) in TITLES]
state = {lm.cid_of(r): r['state_title'].strip() for r in keep if r.get('state_title') and r.get('status') == 'A'}
scns.parse_flatfile = lambda *_a, **_k: iter(keep)

courses = lm.build(set(TITLES))
for c in courses:
    cid = c['courseId']
    seen, uniq = set(), []
    for o in c['offerings']:
        if o['institution'] not in seen:
            seen.add(o['institution'])
            uniq.append(o)
    c.update(offerings=uniq, stateTitle=state.get(cid), contactHours=45, title=TITLES[cid])
    print('%-8s %-36s state=%-46s cr %s n=%d %s' % (cid, c['title'], c['stateTitle'], c['creditHours'], len(uniq),
                                                   [(o['institution'], o.get('credits')) for o in uniq]))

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
r = s.post('%s/api/v1/courses/batch' % lm.BASE, json={'courses': courses}, headers=h, timeout=60)
body = r.json()
print('HTTP', r.status_code, json.dumps({k: body.get('data', {}).get(k) for k in ('created', 'updated', 'unchanged', 'failed')}))
for res in (body.get('data') or {}).get('results', []):
    if res.get('outcome') == 'failed':
        print('  FAILED', res['courseId'], res.get('message'))
