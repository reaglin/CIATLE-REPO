# -*- coding: utf-8 -*-
"""Batch 271: search the Coursedog caches (and any JSON given) for course ids matching a regex."""
import glob, io, json, re, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
pat = re.compile(sys.argv[1])
files = sys.argv[2:] or sorted(glob.glob('scratchpad/*_courses.json'))
for f in files:
    try:
        d = json.load(io.open(f, encoding='utf-8'))
    except Exception as e:
        print('skip', f, e)
        continue
    items = d if isinstance(d, list) else list(d.values())
    for x in items:
        s = json.dumps(x, ensure_ascii=False)
        if pat.search(s[:400]):
            print('==', f)
            print(s[:3000])
            print()
