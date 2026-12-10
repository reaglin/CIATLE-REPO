# -*- coding: utf-8 -*-
"""Batch 292: standards and career codes for one course out of a saved cp_<cip>.json.
    python scratchpad/b292/cpstd.py 0511100302 CTS0018"""
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
cip, course = sys.argv[1], sys.argv[2]
d = json.load(open('scratchpad/b292/cp_%s.json' % cip, encoding='utf-8'))


def txt(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip()


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


print('version', d['programstandards'].get('version') if isinstance(d['programstandards'], dict) else '')
for c in walk(d['programstandards']):
    if c.get('courseNumber') == course:
        print('COURSE', c.get('title'), '|', txt(c.get('description')), '|', txt(c.get('versionNote')))
        for s in c.get('standards') or []:
            print('  S', txt(s.get('title')))
            for b in s.get('benchmarks') or []:
                print('     -', txt(b.get('title') or b.get('description'))[:220])
for c in walk(d['programcareercodes']):
    if c.get('courseNumber') == course:
        print('CAREER', c.get('title'), txt(c.get('description')), txt(c.get('versionNote')))
        for s in c.get('secondaryCareerCodes') or []:
            print('   ', s.get('code'), s.get('title'), s.get('jobOpening'), s.get('medianSalaryHourlyWage'), s.get('projectedGrowthTenYear'))
