# -*- coding: utf-8 -*-
"""Batch 302: query the live UNF catalogue API for a year and print matching records.
    python scratchpad/b302/unfapi.py 2025-2026 PCB3090 ...   (from Tools/)"""
import io
import json
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
year = sys.argv[1]
want = set(sys.argv[2:])
r = requests.get('https://webappsapi.unf.edu/cascade/api/v1/catalog/GetCourses/course?year=' + year, headers=H, timeout=120)
print(r.status_code, len(r.content))
d = r.json()
print('records', len(d))
for c in d:
    cid = (c.get('subjectCode', '') + str(c.get('number', ''))).replace(' ', '')
    if cid in want or (c.get('title') and 'integrity' in c['title'].lower()):
        print(json.dumps(c, ensure_ascii=False, indent=1))
