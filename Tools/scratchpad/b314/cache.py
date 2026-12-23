# -*- coding: utf-8 -*-
"""Batch 314: entries for the batch's ids in the local course caches.  python scratchpad/b314/cache.py ID ...  (from Tools/)"""
import io
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
W = set(sys.argv[1:])


def walk(o, f):
    if isinstance(o, dict):
        vals = [v.replace(' ', '') for v in o.values() if isinstance(v, str) and len(v) < 12]
        if W & set(vals):
            print('##', f, json.dumps({k: v for k, v in o.items() if v not in (None, '', [], {})}, ensure_ascii=False)[:2200])
            return
        for k, v in o.items():
            if k.replace(' ', '') in W:
                print('##', f, k, json.dumps(v, ensure_ascii=False)[:2200])
            else:
                walk(v, f)
    elif isinstance(o, list):
        for v in o:
            walk(v, f)


for f in ('fau_courses', 'fiu_courses', 'ucf_courses', 'ucf_courses_idx'):
    walk(json.load(io.open('scratchpad/%s.json' % f, encoding='utf-8')), f)
