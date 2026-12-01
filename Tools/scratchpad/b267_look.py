# -*- coding: utf-8 -*-
"""Batch 267: show every flat-file row (public or not) for the requested ids."""
import io, json, os, sys
sys.path.insert(0, 'scratchpad')
import scns
scns.institution_map = lambda o=None: json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
import list_missing as lm
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
IDS = set(sys.argv[1:])
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in IDS:
        print(c, {k: v for k, v in r.items() if v})
