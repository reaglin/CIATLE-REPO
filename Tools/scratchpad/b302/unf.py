# -*- coding: utf-8 -*-
"""Batch 302: print UNF API course records.  python scratchpad/b302/unf.py PCB3090 EEE3308 (from Tools/)"""
import io
import json
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
d = json.load(open('scratchpad/unf_courses_2026-2027.json', encoding='utf-8'))
print('records', len(d))
want = set(sys.argv[1:])
for c in d:
    if (c.get('subjectCode', '') + str(c.get('number', ''))).replace(' ', '') in want:
        print(json.dumps(c, ensure_ascii=False, indent=1))
