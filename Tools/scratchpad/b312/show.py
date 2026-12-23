# -*- coding: utf-8 -*-
"""Batch 312: text windows from saved pages.  python scratchpad/b312/show.py REGEX WIDTH FILE ...  (from Tools/)"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
key, w = sys.argv[1], int(sys.argv[2])
for f in sys.argv[3:]:
    t = open('scratchpad/b312/pages/' + f, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    m = list(re.finditer(key, t))[:2]
    print('##', f, [t[max(0, x.start() - 60):x.start() + w] for x in m] or t[:w])
