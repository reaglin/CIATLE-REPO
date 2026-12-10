# -*- coding: utf-8 -*-
"""Batch 292: first N chars (after the URL line) of every saved page, or of the named ones.
    python scratchpad/b292/heads.py [N] [file-stem ...]"""
import io
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
a = sys.argv[1:]
n = int(a.pop(0)) if a and a[0].isdigit() else 300
d = 'scratchpad/b292/pages'
names = [x + '.txt' for x in a] or sorted(os.listdir(d))
for f in names:
    t = open(os.path.join(d, f), encoding='utf-8').read()
    u, _, body = t.partition('\n')
    print(f, u)
    print('   ', body[:n].replace('\n', ' '))
