# -*- coding: utf-8 -*-
"""Batch 264: print cached Coursedog catalog entries (FIU, FAU, FSU, FSCJ, NWFSC) for course ids.

    python scratchpad/b264_cache.py COP3410C MAC1105 ...
"""
import io
import json
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ids = {a.upper() for a in sys.argv[1:]}


def rows_of(d):
    if isinstance(d, list):
        return d
    if isinstance(d, dict):
        for k in ('courses', 'data', 'items'):
            if isinstance(d.get(k), list):
                return d[k]
        return list(d.values())
    return []


for f in ('fiu', 'fau', 'fsu', 'fscj', 'nwfsc'):
    d = json.load(io.open('scratchpad/%s_courses.json' % f, encoding='utf-8'))
    for r in rows_of(d):
        if not isinstance(r, dict):
            continue
        code = (r.get('code') or r.get('courseCode') or
                (str(r.get('subjectCode') or '') + str(r.get('courseNumber') or ''))).replace(' ', '')
        if code.upper() in ids:
            print('==', f, code, '|', r.get('name') or r.get('title') or r.get('longName'))
            for k in ('description', 'prerequisites', 'requisites', 'credits', 'notes'):
                v = r.get(k)
                if v:
                    print('   ', k, ':', str(v)[:1200])
