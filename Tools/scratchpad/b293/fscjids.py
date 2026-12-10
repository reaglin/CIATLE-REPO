# -*- coding: utf-8 -*-
"""Batch 293: resolve FSCJ Coursedog course ids.  python scratchpad/b293/fscjids.py ID ..."""
import json
import sys

d = json.load(open('scratchpad/fscj_courses.json', encoding='utf-8'))
ids = set(sys.argv[1:])


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


for o in walk(d):
    if not o.get('code'):
        continue
    for k, v in o.items():
        if isinstance(v, (str, int)) and str(v) in ids:
            print(k, v, o.get('code'), o.get('longName'))
