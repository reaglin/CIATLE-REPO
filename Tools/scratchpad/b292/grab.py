# -*- coding: utf-8 -*-
"""Batch 292: print a window of a saved page around each occurrence of a phrase.
    python scratchpad/b292/grab.py <url-or-file> "CET 2615C" [chars]"""
import hashlib
import io
import os
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
src, pat = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
fn = src if os.path.exists(src) else os.path.join('scratchpad/b292/pages', hashlib.md5(src.encode()).hexdigest()[:10] + '.txt')
t = open(fn, encoding='utf-8').read()
for m in re.finditer(pat, t):
    print('>>', t[max(0, m.start() - 100): m.start() + n])
    print()
