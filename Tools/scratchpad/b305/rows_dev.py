# -*- coding: utf-8 -*-
"""Batch 305: compact SCNS rows.  python scratchpad/b305/rows_dev.py ID ... (from Tools/)"""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
sys.stdout.reconfigure(encoding='utf-8')
import scns  # noqa: E402

M = json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
scns.institution_map = lambda o=None: M
import list_missing as lm  # noqa: E402

ids = set(sys.argv[1:])
out = []
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in ids:
        k = str(int(r.get('institution')))
        i = M.get(k, k).split(' - ')[0]
        out.append((c, str(i), r.get('inst_title'), r.get('credit'), r.get('clock_hours'), r.get('state_title'),
                    r.get('common_prereq'), r.get('dt_effective'), r.get('dt_created'), r.get('status'), r.get('transferable')))
for o in sorted(out):
    print(' | '.join(str(x) for x in o))
