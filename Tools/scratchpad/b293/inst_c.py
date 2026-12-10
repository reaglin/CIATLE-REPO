# -*- coding: utf-8 -*-
"""Batch 293: names and public/private for institution short codes.  python scratchpad/b293/inst_c.py AU HC ..."""
import json
import sys

sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

m = json.load(open('scratchpad/inst_map.json', encoding='utf-8'))
want = set(sys.argv[1:])
for k, v in m.items():
    c = v.split(' - ')[0]
    if c in want:
        print(k, v, 'public' if scns.is_public(c) else 'NOT public')
