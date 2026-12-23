# -*- coding: utf-8 -*-
"""Batch 313: public carriers of same-subject courses, by title, and of named ids (one pass).  python scratchpad/b313/twins.py  (from Tools/)"""
import collections
import io
import json
import re
import sys

sys.path.insert(0, 'scratchpad')
sys.stdout.reconfigure(encoding='utf-8')
import scns  # noqa: E402

imap = json.load(io.open('scratchpad/inst_map.json', encoding='utf-8'))
scns.institution_map = lambda o=None: imap
import list_missing as lm  # noqa: E402

RX = re.compile(r'(COMPUTER|DIGITAL|CYBER|NETWORK|MOBILE|MEDIA).*FORENSIC|INTRUSION|DISASTER (RECOV|PREP)|CONTINGENCY PLAN|BUSINESS CONTIN|SCRIPTING|'
                r'SECURITY OPERATION|CYBER ?OPS|CYSA|PENETRATION|PENTEST|ETHICAL HACK|ETHIC.*(TECHNOLOG|COMPUT|CYBER)|(TECHNOLOG|COMPUT).*ETHIC|'
                r'CYBER ?SECURITY OPERATIONS|CYBER ?SECURITY ANAL|INFORMATION ASSURANCE')
IDS = set(sys.argv[1:])
out = collections.defaultdict(lambda: [None, set(), set()])
for r in scns.parse_flatfile(lm.FLAT):
    if r.get('status') != 'A':
        continue
    cid = lm.cid_of(r)
    t = '%s | %s' % (r.get('state_title') or '', r.get('inst_title') or '')
    if cid not in IDS and not RX.search(t):
        continue
    if cid[:3] not in ('CIS', 'CTS', 'CNT', 'CET', 'CAP', 'CGS', 'COP', 'CJE', 'CJL', 'CJT', 'CCJ', 'ISM', 'CEN', 'EEL', 'DSC', 'PHI', 'EET'):
        continue
    code = imap.get(r['institution'].lstrip('0'), r['institution']).split(' - ')[0]
    if not scns.is_public(code):
        continue
    o = out[cid]
    o[0] = r.get('state_title')
    o[1].add('%s:%s' % (code, str(r.get('credit')).replace('.0', '')))
    o[2].add((r.get('inst_title') or '')[:46])
for k in sorted(out):
    o = out[k]
    print(k, '|', o[0], '|', ' '.join(sorted(o[1])), '|', '; '.join(sorted(o[2])[:3]))
