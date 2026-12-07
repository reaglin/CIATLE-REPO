# -*- coding: utf-8 -*-
"""Batch 281: SCNS flat-file rows (all statuses) for the given course ids. python scratchpad/b281/flat.py ID ... (from Tools/)"""
import io
import sys

sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
want = set(sys.argv[1:])
for r in scns.parse_flatfile('scratchpad/crslist.txt', active_only=False):
    blob = ' '.join(str(v) for v in r.values()).replace(' ', '')
    if any(w in blob for w in want):
        print(dict((k, v.strip() if isinstance(v, str) else v) for k, v in r.items()))
