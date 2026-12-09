# -*- coding: utf-8 -*-
"""Batch 286: print cached catalogue entries for the requested CAI ids.  python scratchpad/b286/cache.py (from Tools/)"""
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
PAT = re.compile(r'CAI\s?(4105|4104|3821|3822|2820|2800|1020)')
KEYS = ('code', 'name', 'title', 'longName', 'description', 'credits', 'prerequisites', 'requisites', 'courseNumber',
        'subjectCode', 'hours', 'contactHours', 'components', 'effectiveStartDate', 'catalogDescription', 'prereq', 'desc',
        'courseGroupId', 'id')


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


for f in ['fiu_courses.json', 'nwfsc_courses.json', 'ucf_courses.json', 'unf_courses_2026-2027.json']:
    d = json.load(open('scratchpad/' + f, encoding='utf-8'))
    for o in walk(d):
        head = ' '.join(str(o.get(k, '')) for k in ('code', 'subjectCode', 'courseNumber', 'name', 'title'))
        if not PAT.search(head) and not PAT.search(str(o.get('code', '')).replace(' ', '')):
            continue
        keep = {k: o[k] for k in KEYS if k in o}
        s = json.dumps(keep, ensure_ascii=False)
        print(f, '::', s[:2500])
        print()
