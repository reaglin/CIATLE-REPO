# -*- coding: utf-8 -*-
"""Batch 274: probe Indian River smartcatalogiq slugs for EET 2515C and EET 2527C and print the entry text.

    python scratchpad/b274_irsc.py      (run from Tools/)
"""
import html as H
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0 Safari/537.36'}
SLUGS = ['eet-engineering-technology-electrical-electronics', 'eet-engineering-technology-electronics',
         'eet-electrical-engineering-technology', 'eet-engineering-technology',
         'eet-engineering-technology-electrical']
for cid in ('eet-2515c', 'eet-2527c'):
    for s in SLUGS:
        u = 'https://irsc.smartcatalogiq.com/en/current/catalog/courses/%s/2000/%s' % (s, cid)
        r = requests.get(u, headers=UA, timeout=40)
        t = H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ',
                                                                         r.text))))
        print('##', r.status_code, u, len(t))
        if r.status_code == 200:
            m = re.search(cid.upper().replace('-', ' ')[:8], t, re.I)
            print(t[m.start() if m else 0:][:1500])
            break
