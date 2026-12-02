# -*- coding: utf-8 -*-
"""Batch 270: print cached NWFSC / FSCJ Coursedog rows and Daytona CSV rows for the requested ids."""
import csv
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
IDS = set(sys.argv[1:])


def norm(s):
    return re.sub(r'\s+', '', s or '').upper()


for name in ('nwfsc_courses.json', 'fscj_courses.json'):
    data = json.load(io.open('scratchpad/' + name, encoding='utf-8'))
    rows = data if isinstance(data, list) else (data.get('data') or data.get('courses') or list(data.values()))
    for r in rows:
        if not isinstance(r, dict):
            continue
        code = norm(r.get('code') or (str(r.get('subjectCode', '')) + str(r.get('courseNumber', ''))))
        if code in IDS:
            keep = {k: v for k, v in r.items() if k in ('code', 'name', 'longName', 'description', 'credits',
                                                         'requisites', 'effectiveStartDate', 'status',
                                                         'courseTypicallyOffered', 'notes', 'contactHours',
                                                         'customFields')}
            print('==', name, code)
            print(json.dumps(keep, ensure_ascii=False)[:3000])
for r in csv.DictReader(io.open('daytona_courses.csv', encoding='utf-8-sig')):
    if any(norm(v) in IDS for v in r.values()):
        print('== daytona', r)
