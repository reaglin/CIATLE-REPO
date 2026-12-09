# -*- coding: utf-8 -*-
"""Batch 290: phrase check on saved pages.  run.py scratchpad/b290/check.py "URL=>phrase|phrase" ..."""
import glob
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
pages = {}
for f in glob.glob('scratchpad/b290/pages/*.txt'):
    t = open(f, encoding='utf-8').read()
    u, _, body = t.partition('\n')
    pages[u] = body.lower()
for arg in sys.argv[1:]:
    u, _, ph = arg.partition('=>')
    body = pages.get(u)
    if body is None:
        print('MISSING PAGE', u)
        continue
    for p in ph.split('|'):
        i = body.find(p.lower())
        print('OK ' if i >= 0 else 'NO ', u[:70], '::', p, '::', body[max(0, i - 80):i + 120] if i >= 0 else '')
