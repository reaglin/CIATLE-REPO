# -*- coding: utf-8 -*-
"""Batch 281: print key fields of Coursedog cache rows. python scratchpad/b281/cache.py <cache.json> CODE ... (run from Tools/)"""
import io, json, re, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
d = json.load(io.open(sys.argv[1], encoding='utf-8'))
rows = d if isinstance(d, list) else (d.get('data') or list(d.values()))
for r in rows:
    if isinstance(r, dict) and r.get('code') in sys.argv[2:]:
        cf = r.get('customFields') or {}
        print(r.get('code'), '|', r.get('name') or cf.get('_effectiveLongTitle'), '| eff', r.get('effectiveStartDate'), r.get('effectiveEndDate'), '| end', cf.get('scbcrky_max_term_code_end'), '| status', r.get('status'))
        print('  credits', json.dumps(r.get('credits'))[:400])
        print('  desc', re.sub(r'<[^>]+>', ' ', r.get('description') or '')[:1500])
        print('  prereq', re.sub(r'<[^>]+>', ' ', str(cf.get('D61T6') or r.get('requisites') or ''))[:600])
        print()
