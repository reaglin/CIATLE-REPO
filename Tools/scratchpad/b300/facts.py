# -*- coding: utf-8 -*-
"""Batch 300: print context around key phrases on outside pages the guides cite.   python scratchpad/b300/facts.py"""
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


PAGES = [('https://www.isc2.org/certifications/ccsp', ['five years', 'six domains', 'domains', 'Associate']),
         ('https://www.redhat.com/en/services/certification/rhcsa', ['SELinux', 'firewall', 'valid', 'current for']),
         ('https://www.comptia.org/en-us/certifications/cloud/', ['CV0-004', 'Launch', 'Retire'])]
for u, pats in PAGES:
    t = text(u)
    print('#####', u, len(t))
    for p in pats:
        for m in list(re.finditer(re.escape(p), t))[:2]:
            print('  [%s]' % p, t[max(0, m.start() - 200):m.start() + 300])
