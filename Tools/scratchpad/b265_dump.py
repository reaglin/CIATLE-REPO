# -*- coding: utf-8 -*-
"""Batch 265: dump per-institution SCNS offerings for the developmental MAT courses.

    python scratchpad/b265_dump.py MAT0018 MAT0028 MAT0022     (run from Tools/)
"""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
import scns

scns.institution_map = lambda o=None: json.load(io.open(os.path.join('scratchpad', 'inst_map.json'),
                                                        encoding='utf-8'))
import list_missing as lm  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ids = set(sys.argv[1:])
first = True
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in ids:
        if first:
            print('keys:', sorted(r.keys()))
            first = False
        print(c, '|', r.get('inst') or r.get('institution') or r.get('inst_code'), '|', r.get('inst_title'), '|',
              r.get('credit'), '|', r.get('clock_hours'), '|', r.get('state_title'))
