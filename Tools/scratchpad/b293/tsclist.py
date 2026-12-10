# -*- coding: utf-8 -*-
"""Batch 293: find Tallahassee State catalogue coids for course ids (2025-26 catalogue, catoid 23).
    python scratchpad/b293/tsclist.py CTS2123 CIS2222C ..."""
import re
import sys

import requests

H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
ids = sys.argv[1:]
pat = re.compile(r'coid=(\d+)[^>]*>\s*((?:%s)\b[^<]*)' % '|'.join(map(re.escape, ids)))
for p in range(1, 15):
    u = ('https://catalog.tsc.fl.edu/content.php?catoid=23&navoid=3388&filter%5Bitem_type%5D=3'
         '&filter%5Bonly_active%5D=1&filter%5B3%5D=1&filter%5Bcpage%5D=' + str(p))
    t = requests.get(u, headers=H, timeout=45).text
    for m in pat.finditer(t):
        print(p, m.group(1), m.group(2))
