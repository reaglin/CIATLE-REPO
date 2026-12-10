# -*- coding: utf-8 -*-
"""Batch 296: Simple Syllabus course-level record, compact (copy of b294/ss.py).
    python scratchpad/b296/ss.py site "CTS 2317" [maxlen]"""
import ast
import html
import io
import json
import re
import sys
import urllib.parse

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
site, q = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 700
B = 'https://%s.simplesyllabus.com/api2/' % site
items = requests.get(B + 'doc-library-search?search=' + urllib.parse.quote(q), headers=H, timeout=200).json()['items']
want = q.replace(' ', '').upper()
pick = [it for it in items if it['title'].replace(' ', '').upper().startswith(want)]
print('##', site, q, 'hits', len(pick), [(p['title'], p.get('sub_title'), p.get('term_name')) for p in pick[:3]])
if not pick:
    sys.exit()
it = pick[0]
d = requests.get(B + 'doc?code=' + it['code'], headers=H, timeout=200).json()['items'][0]
json.dump(d, open('scratchpad/b296/ss_%s_%s.json' % (site, it['code']), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, default=str)
p = d.get('properties')
p = p if isinstance(p, dict) else ast.literal_eval(p)


def clean(v):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    return re.sub(r'\s+', ' ', s).strip()


for k, v in p.items():
    c = clean(v)
    if k in ('created', 'term_id', 'modified', 'timezone', 'entity_id', 'parent_id', 'entity_type', 'is_active',
             'is_self_active', 'is_parent_active', 'syllabus_due_date', 'subject_name', 'course_number', 'name'):
        continue
    if len(c) < 12 and k.startswith('ca_') and not re.search(r'\d\.\d|[A-Z]{3}', c):
        continue
    if c and c not in ('null', '[]', '{}', 'None'):
        print('  ', k, ':', c[:mx])
print('  URL https://%s.simplesyllabus.com/doc/%s' % (site, it['code']))
