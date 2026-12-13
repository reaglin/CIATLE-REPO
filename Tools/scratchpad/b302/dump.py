# -*- coding: utf-8 -*-
"""Batch 302: print every long string in a saved Simple Syllabus doc.  python scratchpad/b302/dump.py file.json [maxlen]"""
import html
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
d = json.load(open(sys.argv[1], encoding='utf-8'))
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
out = []


def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, path + '.' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, path + '[%d]' % i)
    elif isinstance(o, str) and len(o) > 25 and not o.startswith("'"):
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', o))).strip()
        if t and t not in out:
            out.append(t)
            if re.search(r'(?i)disabilit|withdraw|accommodat|title ix|copyright|grievance|emergency|counsel', t):
                return
            print('-', path[-60:], '|', t[:mx])


walk(d, '')
