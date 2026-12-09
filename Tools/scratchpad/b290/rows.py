# -*- coding: utf-8 -*-
"""Batch 290: every flat-file row (any status) for the given ids, or ids matching a regex on the title.
    python Tools/scratchpad/b290/run.py scratchpad/b290/rows.py ID ...  |  --title REGEX"""
import io
import json
import re
import sys

sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
im = json.load(open('scratchpad/inst_map.json', encoding='utf-8'))
args = sys.argv[1:]
pat = re.compile(args[1], re.I) if args and args[0] == '--title' else None
for r in scns.parse_flatfile('scratchpad/crslist.txt', active_only=False):
    cid = ''.join(r[k].strip() for k in ('prefix', 'level', 'century', 'decade', 'unit', 'lab'))
    if pat:
        if not pat.search(r['inst_title']) or r['status'].strip() not in ('A', 'P') or r['dt_discontinued'].strip():
            continue
    elif cid not in args:
        continue
    code = im.get(str(int(r['institution'])), r['institution']).split(' - ')[0]
    print(cid, code, '|', r['inst_title'].strip(), '|', r['credit'].strip(), r['clock_hours'].strip(), '|', r['status'].strip(),
          'eff', r['dt_effective'].strip(), 'disc', r['dt_discontinued'].strip(), '| state:', r['state_title'].strip())
