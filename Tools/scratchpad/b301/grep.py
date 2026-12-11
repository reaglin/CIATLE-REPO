# -*- coding: utf-8 -*-
"""Batch 301: print text around a pattern in a saved page.   python scratchpad/b301/grep.py file pattern [width]"""
import html
import io
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', s)
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)).replace('\xa0', ' '))
w = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
for m in list(re.finditer(sys.argv[2], t))[:6]:
    print('>>', t[max(0, m.start() - 150):m.start() + w])
