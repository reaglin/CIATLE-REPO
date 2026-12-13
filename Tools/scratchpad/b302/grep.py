# -*- coding: utf-8 -*-
"""Batch 302: grep the visible text of a saved page.  python scratchpad/b302/grep.py file regex [n] [width]"""
import html
import io
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
raw = open(sys.argv[1], encoding='utf-8', errors='replace').read()
n = int(sys.argv[3]) if len(sys.argv) > 3 else 5
w = int(sys.argv[4]) if len(sys.argv) > 4 else 400
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', raw))))
for m in list(re.finditer(sys.argv[2], t))[:n]:
    print('..', t[max(0, m.start() - w // 3):m.start() + w])
