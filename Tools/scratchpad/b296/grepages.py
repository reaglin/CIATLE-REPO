# -*- coding: utf-8 -*-
"""Batch 296: grep saved pages.   python scratchpad/b296/grepages.py FILEID REGEX [max]"""
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
t = open('scratchpad/b296/pages/%s.txt' % sys.argv[1], encoding='utf-8').read()
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 4
for m in list(re.finditer(sys.argv[2], t, re.I))[:mx]:
    print('::', t[max(0, m.start() - 200):m.end() + 300])
