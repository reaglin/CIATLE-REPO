# -*- coding: utf-8 -*-
"""Batch 287: print the courseblock text of saved courseleaf search pages.
    python scratchpad/b287/blocks.py FILE [FILE ...]   (from Tools/)"""
import html
import io
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8', errors='replace').read()
    blocks = re.findall(r'<div class="(?:courseblock|searchresult)[^"]*".*?</div>\s*</div>', t, re.S) or [t]
    print('=====', f, len(blocks), 'blocks')
    for b in blocks[:6]:
        s = re.sub(r'<[^>]+>', ' ', b)
        s = html.unescape(re.sub(r'\s+', ' ', s)).strip()
        print(s[:2500])
        print('--')
