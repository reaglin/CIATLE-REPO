# -*- coding: utf-8 -*-
"""Batch 302: fetch catalogue pages into scratchpad/b302/pages/ and print the text around each course id.
    python scratchpad/b302/fetchall.py [names] (from Tools/)"""
import html
import io
import os
import re
import sys
import time

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
CA = 'https://campusanswers.org/'
URLS = {
    'uf_ece.html': ('https://catalog.ufl.edu/UGRD/courses/electrical_and_computer_engineering/', ['EEL 4248', 'EEE 3308C', 'EEL 4242C', 'EEL 3308']),
    'uwf_eee.html': ('https://catalog.uwf.edu/courseinformation/courses/eee/', ['EEE 3308']),
    'ca_unf_eee3308.html': (CA + 'unf/courses/eee3308', ['EEE']),
    'ca_unf_pcb3090.html': (CA + 'unf/courses/pcb3090', ['PCB']),
    'ca_flpoly_eee3308.html': (CA + 'floridapoly/courses/eee3308', ['EEE']),
    'ca_uf_eel4248.html': (CA + 'uf/courses/eel4248', ['EEL']),
}
os.makedirs('scratchpad/b302/pages', exist_ok=True)
only = set(sys.argv[1:])
for fn, (u, keys) in URLS.items():
    if only and fn not in only:
        continue
    try:
        r = requests.get(u, headers=H, timeout=90)
        open('scratchpad/b302/pages/' + fn, 'wb').write(r.content)
        print('#####', r.status_code, len(r.content), fn, r.url)
        s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
        for k in keys:
            for m in list(re.finditer(re.escape(k), t))[:2]:
                print('  [%s]' % k, t[max(0, m.start() - 100):m.start() + 1200])
    except Exception as e:  # noqa: BLE001
        print('ERR', fn, e)
    time.sleep(1.5)
