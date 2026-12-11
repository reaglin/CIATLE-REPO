# -*- coding: utf-8 -*-
"""Batch 301: fetch up to N Simple Syllabus docs for a course and save each, printing the description-like fields.
    python scratchpad/b301/ssall.py site "CTS 4337" [n]   (from Tools/)"""
import html
import io
import json
import os
import re
import sys
import urllib.parse

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
site, q = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 3
B = 'https://%s.simplesyllabus.com/api2/' % site
os.makedirs('scratchpad/b301/pages', exist_ok=True)
try:
    items = requests.get(B + 'doc-library-search?search=' + urllib.parse.quote(q), headers=H, timeout=200).json()['items']
except Exception as e:  # noqa: BLE001
    print('##', site, q, 'ERROR', e)
    sys.exit(0)
want = q.replace(' ', '').upper()
pick = [it for it in items if it['title'].replace(' ', '').upper().startswith(want)]
print('##', site, q, 'hits', len(pick))


def strings(o, out):
    if isinstance(o, dict):
        for v in o.values():
            strings(v, out)
    elif isinstance(o, list):
        for v in o:
            strings(v, out)
    elif isinstance(o, str) and len(o) > 60:
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', o))).strip()
        if t and t not in out:
            out.append(t)


for it in pick[:n]:
    d = requests.get(B + 'doc?code=' + it['code'], headers=H, timeout=200).json()['items'][0]
    fn = 'scratchpad/b301/pages/ss_%s_%s.json' % (site, it['code'])
    json.dump(d, open(fn, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    print('###', fn, it['title'], it.get('sub_title'), it.get('term_name'))
    out = []
    strings(d, out)
    for t in out:
        if re.search(r'(?i)polic|disabilit|withdraw|accommodat|plagiar|title ix|copyright|attendance|equal|grievance|emergency', t):
            continue
        print('  -', t[:900])
