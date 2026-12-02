# -*- coding: utf-8 -*-
"""Batch 273: confirm each guide is live (title, credits, contact hours, version) and the waiting queue's size.

    python scratchpad/b273_check.py      (run from Tools/)
"""
import io
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
B = 'https://floridacourserepo.com/api/v1/'
for c in ['ETI2411', 'ETD2320', 'ETS1531C', 'ETI2542C', 'ETS2550', 'ETS1680C', 'ETS1681C', 'ETS2681C', 'ETS2424C',
          'ETM1401C', 'ETD2320C']:
    r = requests.get(B + 'courses/%s/guide' % c, timeout=30)
    d = r.json().get('data') or {} if r.status_code == 200 else {}
    print(c, r.status_code, '|', d.get('title'), '|', d.get('credits'), d.get('contactHours'), '|', d.get('version'),
          '|', len(d.get('htmlContent') or ''))
q = requests.get(B + 'queue/guides?status=waiting', timeout=30).json()['data']
items = q.get('items', q) if isinstance(q, dict) else q
print('waiting:', len(items), [i['courseId'] for i in items])
