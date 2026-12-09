# -*- coding: utf-8 -*-
"""Batch 286: general-education, Gordon and clock-hour flags for the batch's carriers.  python scratchpad/b286/flags.py (from Tools/)"""
import io
import json
import sys

sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
im = json.load(open('scratchpad/inst_map.json', encoding='utf-8'))
want = {'CAI4105', 'CAI4104', 'CAI3821C', 'CAI3822C', 'CAI2820C', 'CAI2820', 'CAI2800', 'CAI1020'}
for r in scns.parse_flatfile('scratchpad/crslist.txt', active_only=False):
    cid = r['prefix'].strip() + r['level'].strip() + r['century'].strip() + r['decade'].strip() + r['unit'].strip() + r['lab'].strip()
    if cid not in want:
        continue
    code = im.get(str(int(r['institution'])), r['institution']).split(' - ')[0]
    print(cid, code, 'clock', r['clock_hours'].strip() or '-', 'type', r['credit_type'].strip(),
          'ge', ''.join(k[3:6] for k in ('ge_com', 'ge_hum', 'ge_math', 'ge_nat_sci', 'ge_soc_sci') if r[k].strip() not in ('', 'N')),
          'gordon', r['gordon_rule'].strip(), r['gordon_writing'].strip(), 'cred', r['credential'].strip(), 'prereq', r['common_prereq'].strip(),
          'transf', r['transferable'].strip())
