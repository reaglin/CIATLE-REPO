# -*- coding: utf-8 -*-
"""Batch 292: CPALMS programme data for a programme CIP, saved to scratchpad/b292/cp_<cip>.json,
compact summary printed.   python scratchpad/b292/cp.py 0511100302"""
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, 'scratchpad')
import cpalms  # noqa: E402

cip = sys.argv[1]
out = {}
for ep in ('programInfo', 'programstructure', 'programindustrycertifications', 'programcareercodes', 'programstandards'):
    try:
        out[ep] = cpalms._req('ProgramFrontend/%s?programCIP=%s&version=' % (ep, cip))
    except Exception as e:  # noqa: BLE001
        out[ep] = 'ERR %s' % e
json.dump(out, open('scratchpad/b292/cp_%s.json' % cip, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def txt(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip()


def walk(c, d=0):
    print('  ' * d + '%s %s %s min=%s' % (c.get('componentType'), c.get('courseNumber') or '', c.get('title'), c.get('minimumRequired')),
          {k: v for k, v in c.items() if 'hour' in k.lower()})
    for ch in c.get('children') or []:
        walk(ch, d + 1)


s = out['programstructure']
if isinstance(s, dict):
    for k, v in s.items():
        if k not in ('components', 'description'):
            print(k, str(v)[:300])
    for c in s.get('components') or []:
        walk(c)
for k in ('programindustrycertifications', 'programcareercodes'):
    print('=====', k)
    print(txt(json.dumps(out[k], ensure_ascii=False))[:2500])
print('===== programstandards')
print(txt(json.dumps(out['programstandards'], ensure_ascii=False))[:6000])
