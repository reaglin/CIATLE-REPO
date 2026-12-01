"""Batch 260: per-institution titles, credits, status and sector from the SCNS flat file (run from Tools/)."""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
import scns

MAP = json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
scns.institution_map = lambda o=None: MAP
import list_missing as lm  # noqa: E402

IDS = sys.argv[1:]
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in IDS:
        full = MAP.get(r['institution'].lstrip('0'), '?')
        code = full.split('-')[0].strip()
        print('%-9s %s %-6s %-5s | %s | %s | %s | %s' % (
            c, r['status'], code, scns.sector_of(code) if hasattr(scns, 'sector_of') else '',
            r.get('inst_title'), r.get('credit'), r.get('clock_hours'), full))
