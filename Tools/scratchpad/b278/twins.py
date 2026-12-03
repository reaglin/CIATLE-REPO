# -*- coding: utf-8 -*-
"""Batch 278: public offerings in the given prefixes whose institution title matches a pattern.

    python scratchpad/b278/twins.py "PRINT|BLUEPRINT" ETD ETI BCN      (run from Tools/)
"""
import io
import json
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

scns.institution_map = lambda o=None: json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
import list_missing as lm  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
pat = re.compile(sys.argv[1])
prefixes = set(sys.argv[2:])
imap = scns.institution_map()
hits = defaultdict(list)
for r in scns.parse_flatfile(lm.FLAT):
    cid = lm.cid_of(r)
    if cid[:3] not in prefixes or not pat.search((r.get('inst_title') or '').upper()):
        continue
    info = imap.get(r['institution']) or imap.get(r['institution'].lstrip('0')) or {}
    name = json.dumps(info)
    short = re.match(r'"?([A-Z]+) -', name.strip('"')) if isinstance(info, str) else None
    hits[cid].append('%s:%s:%s' % ((info if isinstance(info, str) else name)[:28], r.get('inst_title'), r.get('credit')))
for cid in sorted(hits):
    print(cid, len(hits[cid]), ' | '.join(hits[cid])[:400])
