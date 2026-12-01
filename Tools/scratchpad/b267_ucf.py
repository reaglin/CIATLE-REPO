# -*- coding: utf-8 -*-
"""Batch 267: UCF Kuali course records by code (EGN 3373 etc.).

    python scratchpad/b267_ucf.py EGN3373 EEL3004C      (run from Tools/)
"""
import io
import json
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
B = 'https://ucf.kuali.co/api/v1/catalog'
cats = requests.get(B + '/public/catalogs/', timeout=60).json()
ug = [c for c in cats if 'ndergrad' in (c.get('title') or '')]
cat = max(ug, key=lambda c: c.get('endDate') or '')
print('catalog', cat.get('title'), cat['_id'])
courses = requests.get(B + '/courses/' + cat['_id'], timeout=120).json()
want = set(sys.argv[1:])
for c in courses:
    code = (c.get('__catalogCourseId') or '').replace(' ', '')
    if code in want:
        d = requests.get('%s/course/%s/%s' % (B, cat['_id'], c['pid']), timeout=60).json()
        keep = {k: v for k, v in d.items() if v not in (None, '', [], {})}
        s = re.sub(r'<[^>]+>', ' ', json.dumps(keep, ensure_ascii=False))
        print('##', code, s[:3500])
