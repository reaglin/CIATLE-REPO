# -*- coding: utf-8 -*-
"""Batch 299: dump SCNS flat-file rows for given ids.  python scratchpad/b299/rows.py ID ... (from Tools/)"""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
sys.stdout.reconfigure(encoding='utf-8')
import scns  # noqa: E402

scns.institution_map = lambda o=None: json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
import list_missing as lm  # noqa: E402

ids = set(sys.argv[1:])
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in ids:
        print(c, dict((k, v) for k, v in r.items() if v not in (None, '')))
