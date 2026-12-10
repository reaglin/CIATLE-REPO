# -*- coding: utf-8 -*-
"""Batch 297: dump every long text string in a saved Simple Syllabus doc.   python scratchpad/b297/ssdump.py <json> [minlen] [maxlen]"""
import html
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
d = json.load(open(sys.argv[1], encoding='utf-8'))
mn = int(sys.argv[2]) if len(sys.argv) > 2 else 40
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 2500
seen = set()


def txt(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', str(h or '')))).strip()


def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('history', 'history_recent', 'previous_snapshot', 'editors', 'active_users'):
                continue
            walk(v, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, path)
    elif isinstance(o, str):
        t = txt(o)
        if len(t) >= mn and t not in seen and not re.fullmatch(r'[0-9a-f\-T:.+]+', t):
            seen.add(t)
            print(path[-40:], ':', t[:mx])


walk(d)
