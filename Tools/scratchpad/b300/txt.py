# -*- coding: utf-8 -*-
"""Batch 300: print the text of a saved page around a regex.   python scratchpad/b300/txt.py <file> [regex] [chars]"""
import html
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', s)
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
if len(sys.argv) < 3:
    print(t[:3000])
    sys.exit(0)
n = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
for m in list(re.finditer(sys.argv[2], t))[:4]:
    print('====', m.start())
    print(t[max(0, m.start() - 100):m.start() + n])
