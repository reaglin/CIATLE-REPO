# -*- coding: utf-8 -*-
"""Batch 293: print the course heading on Tallahassee State preview pages for a range of coids (catoid 23).
    python scratchpad/b293/tscscan.py 27195 27215"""
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
a, b = int(sys.argv[1]), int(sys.argv[2])
for c in range(a, b + 1):
    t = requests.get('https://catalog.tsc.fl.edu/preview_course_nopop.php?catoid=23&coid=%d' % c, headers=H, timeout=45).text
    m = re.search(r'<title>([^<]*)</title>', t)
    print(c, m.group(1).strip()[:70] if m else len(t))
