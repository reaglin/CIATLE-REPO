# -*- coding: utf-8 -*-
"""Batch 298: print the visible text of a saved HTML page.   python scratchpad/b298/txt.py <file> [start] [len] [needle]"""
import html
import io
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', s)
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
n = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
if len(sys.argv) > 4:
    i = t.find(sys.argv[4])
    a = max(0, i - 200) if i >= 0 else a
    print('needle at', i)
print(len(t), t[a:a + n])
