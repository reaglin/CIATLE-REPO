"""Batch 259: per-institution titles, credits and clock hours from the SCNS flat file (run from Tools/)."""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
import scns

scns.institution_map = lambda o=None: json.load(io.open(os.path.join('scratchpad', 'inst_map.json'),
                                                        encoding='utf-8'))
import list_missing as lm  # noqa: E402

IDS = sys.argv[1:]
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in IDS:
        print(c, r.get('inst') or r.get('institution'), '|', r.get('inst_title'), '|', r.get('credit'), '|',
              r.get('clock_hours'), '|', r.get('state_title'), '| public' if scns.is_public(
                  r.get('inst') or r.get('institution') or '') else '| PRIVATE')
