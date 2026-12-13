# -*- coding: utf-8 -*-
"""Batch 302: probe URLs, save, print status/size and text around keys.  python scratchpad/b302/probe.py key url [url...]"""
import hashlib
import html
import io
import re
import sys
import time

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
key = sys.argv[1]
for u in sys.argv[2:]:
    try:
        r = requests.get(u, headers=H, timeout=60)
    except Exception as e:  # noqa: BLE001
        print('ERR', u, e)
        continue
    fn = 'scratchpad/b302/pages/p_%s.html' % hashlib.md5(u.encode()).hexdigest()[:8]
    open(fn, 'wb').write(r.content)
    s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
    hits = [m.start() for m in re.finditer(key, t)]
    print('#####', r.status_code, len(r.content), fn, r.url, 'hits', len(hits))
    for h in hits[:2]:
        print('   ', t[max(0, h - 150):h + 1000])
    time.sleep(1.5)
