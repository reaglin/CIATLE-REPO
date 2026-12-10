# -*- coding: utf-8 -*-
"""Batch 299: fetch up to N Simple Syllabus docs for a course and save each.
    python scratchpad/b299/ssall.py site "CET 2894C" [n]   (from Tools/)"""
import io
import json
import sys
import urllib.parse

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
site, q = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 4
B = 'https://%s.simplesyllabus.com/api2/' % site
try:
    items = requests.get(B + 'doc-library-search?search=' + urllib.parse.quote(q), headers=H, timeout=200).json()['items']
except Exception as e:  # noqa: BLE001
    print('##', site, q, 'ERROR', e)
    sys.exit(0)
want = q.replace(' ', '').upper()
pick = [it for it in items if it['title'].replace(' ', '').upper().startswith(want)]
print('##', site, q, 'hits', len(pick))
for it in pick[:n]:
    d = requests.get(B + 'doc?code=' + it['code'], headers=H, timeout=200).json()['items'][0]
    fn = 'scratchpad/b299/pages/ss_%s_%s.json' % (site, it['code'])
    json.dump(d, open(fn, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    print(fn, it['title'], it.get('sub_title'), it.get('term_name'), len(json.dumps(d)))
