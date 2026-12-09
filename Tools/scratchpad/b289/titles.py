# -*- coding: utf-8 -*-
"""Batch 289: active public offerings whose institution title matches a pattern.
    python scratchpad/b289/titles.py "REGEX" (from Tools/)"""
import io
import json
import re
import sys

sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
im = json.load(open('scratchpad/inst_map.json', encoding='utf-8'))
pat = re.compile(sys.argv[1], re.I)
for r in scns.parse_flatfile('scratchpad/crslist.txt', active_only=False):
    if r['status'].strip() not in ('A', 'P') or r['dt_discontinued'].strip():
        continue
    if not pat.search(r['inst_title']):
        continue
    cid = r['prefix'].strip() + r['level'].strip() + r['century'].strip() + r['decade'].strip() + r['unit'].strip() + r['lab'].strip()
    code = im.get(str(int(r['institution'])), r['institution']).split(' - ')[0]
    try:
        if not scns.is_public(code):
            continue
    except Exception:
        continue
    print(cid, code, r['inst_title'].strip(), r['credit'].strip(), r['status'], r['dt_effective'].strip())
