# -*- coding: utf-8 -*-
"""Batch 292: list each outside link in the given drafts and whether a fetched page for it is on disk.
    python scratchpad/b292/linkcheck.py ID ..."""
import glob
import json
import re
import sys

fetched = set()
for f in glob.glob('scratchpad/b29*/pages/*.txt'):
    fetched.add(open(f, encoding='utf-8').readline().strip())
for c in sys.argv[1:]:
    h = json.load(open('drafts/%s_guide.json' % c, encoding='utf-8'))['html_content']
    for u in re.findall(r'href="(https?://[^"]+)"', h):
        u = u.replace('&amp;', '&')
        print('OK ' if u in fetched else '-- ', c, u)
