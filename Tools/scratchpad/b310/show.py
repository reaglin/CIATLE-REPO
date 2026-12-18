# -*- coding: utf-8 -*-
"""Batch 310: print text windows from a saved page.
    python scratchpad/b310/show.py FILE REGEX [WIDTH] [MAX]  (from Tools/)"""
import html
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
f, key = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 3
t = open('scratchpad/b310/pages/' + f, encoding='utf-8', errors='replace').read()
t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
for m in list(re.finditer(key, t, re.I))[:mx]:
    print('>>', t[max(0, m.start() - 100):m.start() + w])
    print()
