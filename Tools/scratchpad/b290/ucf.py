# -*- coding: utf-8 -*-
"""Batch 290: UCF Kuali catalogue entries for the given ids.  run.py scratchpad/b290/ucf.py CAI4823 ESI6630"""
import io
import json
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
B = 'https://ucf.kuali.co/api/v1/catalog'
H = {'User-Agent': 'Mozilla/5.0'}
cats = requests.get(B + '/public/catalogs/', headers=H, timeout=60).json()
for c in cats:
    print('catalog', c.get('_id'), c.get('title'))
want = sys.argv[1:]
for c in cats:
    t = c.get('title', '')
    if not re.search(r'2026-2027 Undergraduate', t):
        continue
    courses = requests.get(B + '/courses/' + c['_id'], headers=H, timeout=120).json()
    for x in courses:
        code = (x.get('__catalogCourseId') or '').replace(' ', '')
        if code in want:
            d = requests.get(B + '/course/' + c['_id'] + '/' + x['pid'], headers=H, timeout=60).json()
            keep = {k: v for k, v in d.items() if not k.startswith('_') or k == '__catalogCourseId'}
            print('==', t, code)
            keep.pop('prerequisites', None)
            print(json.dumps(keep, ensure_ascii=False)[:4000])
