# -*- coding: utf-8 -*-
"""Batch 304: print text around a regex in a fetched HTML page.  python -I scratchpad/b304/ctx.py <file> <regex> [width]"""
import html
import io
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
t = io.open(sys.argv[1], encoding='utf-8', errors='replace').read()
t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
w = int(sys.argv[3]) if len(sys.argv) > 3 else 400
for m in list(re.finditer(sys.argv[2], t))[:4]:
    print('...', t[max(0, m.start() - 100):m.start() + w], '\n')
