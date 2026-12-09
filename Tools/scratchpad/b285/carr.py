# -*- coding: utf-8 -*-
"""Batch 285: carriers of the given CAI ids from the SCNS flat file.  python scratchpad/b285/carr.py ID ... (from Tools/)"""
import io
import json
import sys

sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
im = json.load(open('scratchpad/inst_map.json', encoding='utf-8'))
want = set(sys.argv[1:])
for r in scns.parse_flatfile('scratchpad/crslist.txt', active_only=False):
    cid = r['prefix'].strip() + r['level'].strip() + r['century'].strip() + r['decade'].strip() + r['unit'].strip() + r['lab'].strip()
    if cid not in want:
        continue
    inst = im.get(str(int(r['institution'])), r['institution'])
    code = inst.split(' - ')[0]
    try:
        pub = scns.is_public(code)
    except Exception:
        pub = '?'
    print(cid, '|', inst[:50], '|', pub, '|', r['inst_title'].strip(), '|', r['credit'].strip(), '|', r['status'],
          r['dt_effective'].strip(), r['dt_discontinued'].strip(), '| old', r['id_course_old'].strip())
