# -*- coding: utf-8 -*-
"""Batch 296: compact active SCNS rows per id (public carriers marked).   python scratchpad/b296/rows.py ID ..."""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
sys.stdout.reconfigure(encoding='utf-8')
import scns  # noqa: E402

imap = json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
scns.institution_map = lambda o=None: imap
import list_missing as lm  # noqa: E402

ids = set(sys.argv[1:])
allst = '--all' in ids
ids.discard('--all')
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c not in ids:
        continue
    if r.get('status') != 'A' and not allst:
        continue
    inst = imap.get(r['institution'].lstrip('0')) or imap.get(r['institution']) or r['institution']
    code = inst.get('code') if isinstance(inst, dict) else inst
    pub = scns.is_public(code) if hasattr(scns, 'is_public') else '?'
    print('%-8s %-7s pub=%-5s %-45s cr=%-5s hrs=%-5s eff=%s disc=%s | %s' % (
        c, code, pub, (r.get('inst_title') or '')[:45], r.get('credit'), r.get('clock_hours'), r.get('dt_effective'),
        r.get('dt_discontinued'), r.get('state_title')))
