"""Batch 259: look up course records in the Coursedog caches (FIU, FAU, FSCJ, NWFSC)."""
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ids = [a.replace(' ', '').upper() for a in sys.argv[1:]]
import glob
for name in sorted(os.path.basename(p) for p in glob.glob(os.path.join(HERE, '*_courses.json'))):
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        print(name, 'missing')
        continue
    data = json.load(io.open(p, encoding='utf-8'))
    rows = data if isinstance(data, list) else (data.get('data') or data.get('courses') or list(data.values()))
    for row in rows:
        if not isinstance(row, dict):
            continue
        code = (str(row.get('code') or '') or (str(row.get('subjectCode') or '') + str(row.get('courseNumber') or '')))
        code = re.sub(r'\s+', '', code).upper()
        if code in ids:
            keep = {k: row.get(k) for k in ('code', 'name', 'longName', 'description', 'credits',
                                             'requisites', 'prerequisites', 'status', 'effectiveStartDate')
                    if row.get(k)}
            print('==', name, code)
            print(json.dumps(keep, ensure_ascii=False)[:2500])
