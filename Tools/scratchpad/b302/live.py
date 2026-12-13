# -*- coding: utf-8 -*-
"""Batch 302: show guide scalars (and optional regex context) for live guides.
    python scratchpad/b302/live.py [--grep REGEX] ID ...  (from Tools/)"""
import html
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
BASE = 'https://floridacourserepo.com/api/v1'
args = sys.argv[1:]
rx = None
if args and args[0] == '--grep':
    rx, args = args[1], args[2:]
for c in args:
    r = requests.get('%s/courses/%s/guide' % (BASE, c), timeout=60)
    if r.status_code != 200:
        print(c, 'guide', r.status_code)
        continue
    d = r.json().get('data') or {}
    h = d.get('htmlContent') or d.get('html_content') or ''
    print(c, '|', d.get('title'), '| cr', d.get('credits'), '| hrs', d.get('contactHours'), '| v', d.get('version'), '| len', len(h))
    if rx:
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h)))
        for m in list(re.finditer(rx, t))[:4]:
            print('    ..', t[max(0, m.start() - 200):m.start() + 300])
