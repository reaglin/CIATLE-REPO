# -*- coding: utf-8 -*-
"""Batch 287: every CAI course Broward College carries in the SCNS flat file.  python scratchpad/b287/bcai.py (from Tools/)"""
import io
import json
import sys

sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
im = json.load(open('scratchpad/inst_map.json', encoding='utf-8'))
for r in scns.parse_flatfile('scratchpad/crslist.txt', active_only=False):
    if r['prefix'].strip() != 'CAI':
        continue
    inst = im.get(str(int(r['institution'])), r['institution']).split(' - ')[0]
    if inst != 'BC':
        continue
    cid = 'CAI' + r['level'].strip() + r['century'].strip() + r['decade'].strip() + r['unit'].strip() + r['lab'].strip()
    print(cid, '|', r['inst_title'].strip(), '|', r.get('state_title', '').strip(), '|', r['credit'].strip(), r['status'],
          r['dt_effective'].strip(), r['dt_discontinued'].strip(), '| clock', r['clock_hours'].strip() or '-')
