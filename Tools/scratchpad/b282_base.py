# -*- coding: utf-8 -*-
"""Batch 282: send the base data (public offerings, title, credits, contact hours) for the guide of this batch.

    python scratchpad/b282_base.py            # dry run
    python scratchpad/b282_base.py --push     (run from Tools/)

Same as b281_base.py. CAI2100C, plus its bare lecture twin CAI2100 (five other colleges) so the twin's page
shows its offerings too.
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
HOURS = {'CAI2100C': 60, 'CAI2100': 45}
CREDITS = {'CAI2100C': 3, 'CAI2100': 3}
TITLE = {'CAI2100C': 'Machine Learning Foundations', 'CAI2100': 'Machine Learning Foundations'}

courses = lm.build(set(HOURS))
got = {c['courseId'] for c in courses}

# List-as-you-go: every CAI course with a public carrier that the site does not list yet (modal title and
# credit from the flat file, as list_missing.py sends them). Courses already listed are left alone.
listed = set()
url = '%s/api/v1/courses/catalog?prefix=CAI&pageSize=1000' % lm.BASE
cat = lm.requests.get(url, timeout=60).json()['data']
for it in cat.get('items') or cat.get('courses') or []:
    listed.add(it['courseId'])
allcai = {lm.cid_of(r) for r in scns.parse_flatfile(lm.FLAT) if r['status'] == 'A' and r['prefix'].strip().upper() == 'CAI'}
extra = sorted(allcai - listed - set(HOURS))
print('listed on site:', len(listed), '| CAI ids in flat file:', len(allcai), '| to list now:', len(extra))
if extra:
    for c in lm.build(set(extra)):
        c['title'] = c['title'].replace(' in Ece', ' in ECE').replace(' Aws', ' AWS').replace(' Llms', ' LLMs')
        courses.append(c)
for cid in sorted(set(HOURS) - got):
    courses.append({'courseId': cid, 'title': TITLE[cid], 'replaceOfferings': False})
for c in courses:
    cid = c['courseId']
    if cid not in HOURS:
        continue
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
