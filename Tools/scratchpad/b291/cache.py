# -*- coding: utf-8 -*-
"""Batch 290: cached Coursedog entries for the given ids (e.g. CAI4775).  run.py scratchpad/b290/cache.py ID ..."""
import io
import json
import os
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ids = sys.argv[1:]
PAT = re.compile('|'.join(re.escape(i[:3]) + r'\s?' + re.escape(i[3:]) + r'(?![0-9A-Z])' for i in ids))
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
        print(f, '::', json.dumps(keep, ensure_ascii=False)[:3000])
        print()
