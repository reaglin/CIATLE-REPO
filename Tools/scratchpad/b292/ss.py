# -*- coding: utf-8 -*-
"""Batch 292: Simple Syllabus public library: search a course and print the course-level properties of the first hit.
    python scratchpad/b292/ss.py <site> "CET 2615C"      (site e.g. southflorida, valenciacollege)"""
import ast
import io
import json
import sys
import urllib.parse

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
site, q = sys.argv[1], sys.argv[2]
B = 'https://%s.simplesyllabus.com/api2/' % site
items = requests.get(B + 'doc-library-search?search=' + urllib.parse.quote(q), headers=H, timeout=45).json()['items']
for it in items:
    print('HIT', it['code'], it['title'], it.get('sub_title'), it.get('term_name'))
want = q.replace(' ', '').upper()
pick = [it for it in items if it['title'].replace(' ', '').upper().startswith(want)] or items[:1]
for it in pick[:1]:
    d = requests.get(B + 'doc?code=' + it['code'], headers=H, timeout=45).json()['items'][0]
    p = d.get('properties')
    p = p if isinstance(p, dict) else ast.literal_eval(p)
    for k, v in p.items():
        print(k, ':', v)
    json.dump(d, open('scratchpad/b292/ss_%s_%s.json' % (site, it['code']), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
