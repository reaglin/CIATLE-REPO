# -*- coding: utf-8 -*-
"""Batch 274: confirm each guide is live (title, credits, contact hours, version) and the waiting queue's size.

    python scratchpad/b274_check.py      (run from Tools/)
"""
import io
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
B = 'https://floridacourserepo.com/api/v1/'
for c in ['EET2515C', 'EET2527C', 'ETI2843C', 'ETI1486C', 'EET2271C']:
    r = requests.get(B + 'courses/%s/guide' % c, timeout=30)
    d = r.json().get('data') or {} if r.status_code == 200 else {}
    print(c, r.status_code, '|', d.get('title'), '|', d.get('credits'), d.get('contactHours'), '|', d.get('version'),
          '|', len(d.get('htmlContent') or ''))
r = requests.get(B + 'courses/CAI2100C', timeout=30)
print('CAI2100C', r.status_code, (r.json().get('data') or {}).get('title'))
q = requests.get(B + 'queue/guides?status=waiting', timeout=30).json()['data']
items = q.get('items', q) if isinstance(q, dict) else q
print('waiting:', len(items), [i['courseId'] for i in items])
