# -*- coding: utf-8 -*-
"""Per-institution credits / clock hours / titles from the SCNS flat file (public only).
    python scratchpad/cached_run.py b305/edf_cr.py EDF1030 ...   or  --prefix EDF --like manag"""
import sys, os
sys.path.insert(0, 'scratchpad')
import scns
from carriers import cid_of, code_of

args = sys.argv[1:]
imap = {k: code_of(v) for k, v in scns.institution_map().items()}
public = {k for k, c in imap.items() if scns.is_public(c)}
pfx = like = None
want = set()
if args and args[0] == '--prefix':
    pfx = args[1].upper()
    if len(args) > 3:
        like = args[3].lower()
else:
    want = {a.upper() for a in args}
for r in scns.parse_flatfile(os.path.join('scratchpad', 'crslist.txt')):
    if r['status'] != 'A':
        continue
    cid = cid_of(r)
    if want and cid not in want:
        continue
    if pfx and not cid.startswith(pfx):
        continue
    t = (r.get('inst_title') or '').strip()
    if like and like not in t.lower():
        continue
    inst = r['institution'].lstrip('0')
    if inst in public:
        print('%-9s %-6s cr=%-5s clk=%-5s %s' % (cid, imap[inst], r.get('credit'), r.get('clock_hours'), t))
