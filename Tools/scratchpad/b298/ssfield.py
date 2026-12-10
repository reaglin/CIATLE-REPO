# -*- coding: utf-8 -*-
"""Batch 298: print every properties.* text field of a saved Simple Syllabus doc in full.   python scratchpad/b298/ssfield.py <json>"""
import html
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
d = json.load(open(sys.argv[1], encoding='utf-8'))


def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('history', 'history_recent', 'previous_snapshot', 'editors', 'active_users'):
                continue
            walk(v, path + '.' + k)
    elif isinstance(o, list):
        for v in o:
            walk(v, path)
    elif isinstance(o, str) and '.properties.' in path:
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', o))).strip()
        if len(t) > 20:
            print(path[-30:], ':', t, '\n')


walk(d)
