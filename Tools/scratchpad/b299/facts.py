# -*- coding: utf-8 -*-
"""Batch 299: print context around key phrases on the outside pages the guides link.   python scratchpad/b299/facts.py"""
import html
import re
import sys

import requests

sys.stdout.reconfigure(encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131.0'}


def text(u):
    s = requests.get(u, headers=H, timeout=60).text
    s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


PAGES = [('https://www.comptia.org/en-us/certifications/a/', ['220-1', 'Core 2', 'launch', 'V15', 'retire']),
         ('https://www.lpi.org/our-certifications/lpic-1-overview/', ['101-500', '102-500', 'Version', 'valid']),
         ('https://catalog.uwf.edu/graduate/informationtechnology/', ['CET 6882', 'Network']),
         ('https://csrc.nist.gov/pubs/sp/800/86/final', ['Date Published', 'Abstract'])]
for u, pats in PAGES:
    t = text(u)
    print('#####', u, len(t))
    for p in pats:
        for m in list(re.finditer(re.escape(p), t))[:2]:
            print('  [%s]' % p, t[max(0, m.start() - 150):m.start() + 250])
