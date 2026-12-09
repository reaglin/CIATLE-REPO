# -*- coding: utf-8 -*-
"""Batch 287: every flat-file row carrying the given id_course_old values (renumbering trail).
    python scratchpad/b287/oldid.py 0259829 0262597   (from Tools/)"""
import io
import json
import sys

sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
im = json.load(open('scratchpad/inst_map.json', encoding='utf-8'))
want = set(sys.argv[1:])
for r in scns.parse_flatfile('scratchpad/crslist.txt', active_only=False):
    if r['id_course_old'].strip() not in want:
        continue
    cid = r['prefix'].strip() + r['level'].strip() + r['century'].strip() + r['decade'].strip() + r['unit'].strip() + r['lab'].strip()
    inst = im.get(str(int(r['institution'])), r['institution']).split(' - ')[0]
    print(r['id_course_old'].strip(), cid, inst, '|', r['inst_title'].strip(), '|', r['state_title'].strip() if 'state_title' in r else '',
          '|', r['credit'].strip(), r['status'], r['dt_effective'].strip(), r['dt_discontinued'].strip())
