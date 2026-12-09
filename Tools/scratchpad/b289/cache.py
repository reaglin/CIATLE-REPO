# -*- coding: utf-8 -*-
"""Batch 289: print cached catalogue entries for the requested CAI ids.  python scratchpad/b289/cache.py (from Tools/)"""
import io
import json
import os
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
PAT = re.compile(r'CAI\s?(6602|6828|4223|4606|2200|4304|4827|5607|6307|3303)')
KEYS = ('code', 'name', 'title', 'longName', 'description', 'credits', 'prerequisites', 'requisites', 'courseNumber',
        'subjectCode', 'hours', 'contactHours', 'components', 'effectiveStartDate', 'catalogDescription', 'prereq', 'desc')


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


for f in sorted(os.listdir('scratchpad')):
    if not f.endswith('_courses.json'):
        continue
    d = json.load(open('scratchpad/' + f, encoding='utf-8'))
    for o in walk(d):
        head = ' '.join(str(o.get(k, '')) for k in ('code', 'subjectCode', 'courseNumber', 'name', 'title'))
        if not PAT.search(head) and not PAT.search(str(o.get('code', '')).replace(' ', '')):
            continue
        keep = {k: o[k] for k in KEYS if k in o}
        print(f, '::', json.dumps(keep, ensure_ascii=False)[:2500])
        print()
