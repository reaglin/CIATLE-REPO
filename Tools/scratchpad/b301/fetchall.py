# -*- coding: utf-8 -*-
"""Batch 301: fetch catalogue pages into scratchpad/b301/pages/ and print the text around each course id.
    python scratchpad/b301/fetchall.py [names] (from Tools/)"""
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
    'bc_cts.html': ('https://catalog.broward.edu/course-descriptions/cts/', ['CTS 3326C', 'CTS 4348C']),
    'uwf_cts.html': ('https://catalog.uwf.edu/courseinformation/courses/cts/', ['CTS 4121', 'CTS 5129']),
    'ca_usf_cts3165.html': (CA + 'usf/courses/cts3165', ['CTS']),
    'ca_usf_cts4337.html': (CA + 'usf/courses/cts4337', ['CTS']),
    'ca_santafe_cts4935.html': (CA + 'santafe/courses/cts4935', ['CTS']),
    'ca_bc_cts3326c.html': (CA + 'broward/courses/cts3326c', ['CTS']),
}
os.makedirs('scratchpad/b301/pages', exist_ok=True)
only = set(sys.argv[1:])
for fn, (u, keys) in URLS.items():
    if only and fn not in only:
        continue
    try:
        r = requests.get(u, headers=H, timeout=90)
        open('scratchpad/b301/pages/' + fn, 'wb').write(r.content)
        print('#####', r.status_code, len(r.content), fn, r.url)
        s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
        for k in keys:
            for m in list(re.finditer(re.escape(k), t))[:2]:
                print('  [%s]' % k, t[max(0, m.start() - 100):m.start() + 1200])
    except Exception as e:  # noqa: BLE001
        print('ERR', fn, e)
    time.sleep(1.5)
