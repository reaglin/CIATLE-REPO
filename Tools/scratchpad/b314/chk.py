# -*- coding: utf-8 -*-
"""Batch 314: A+ exam structure, Pasco-Hernando's corequisite, Van Buren and Seminole details.  python scratchpad/b314/chk.py  (from Tools/)"""
import html
import io
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
P = 'scratchpad/b314/pages/p_'


def raw(h):
    return html.unescape(re.sub(r'\s+', ' ', io.open(P + h + '.html', encoding='utf-8', errors='replace').read()))


for name, h, rx, n, w in (('A+', '3a41f220', r'Core 2|1202|two exams', 5, 260), ('PHSC', 'd7cdac62', r'Corequisite', 2, 500),
                          ('VB', '2ae0f38e', r'sergeant', 1, 300), ('IC3', 'fea5de6b', r'(?i)file a complaint', 1, 200)):
    t = raw(h)
    print('##', name, len(t))
    for m in list(re.finditer(rx, t))[:n]:
        print('  ..', t[max(0, m.start() - 120):m.start() + w])
