# -*- coding: utf-8 -*-
"""Batch 300: second round of catalogue fetches.   python scratchpad/b300/fetch2.py (from Tools/)"""
import html
import re
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
URLS = {
    'polk_cts2312c.html': 'https://catalog.polk.edu/preview_course_nopop.php?catoid=54&coid=88189',
    'polk_cts2376c.html': 'https://catalog.polk.edu/preview_course_nopop.php?catoid=54&coid=88113',
    'tsc_cts2381.html': 'https://catalog.tsc.fl.edu/preview_course_nopop.php?catoid=23&coid=26964',
    'ca_santafe_cts.html': 'https://campusanswers.org/santafe/courses/',
    'ca_santafe_cts2858b.html': 'https://campusanswers.org/santafe/courses/cts-2858',
    'ca_hcc_cts2333.html': 'https://campusanswers.org/hcc/courses/cts2333',
    'ca_hillsborough_cts2333.html': 'https://campusanswers.org/hillsborough/courses/cts2333',
    'ca_seminole_cts2371c.html': 'https://campusanswers.org/seminolestate/courses/cts2371c',
}
only = set(sys.argv[1:])
for fn, u in URLS.items():
    if only and fn not in only:
        continue
    try:
        r = requests.get(u, headers=H, timeout=90)
        open('scratchpad/b300/pages/' + fn, 'wb').write(r.content)
        s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
        i = max(0, t.find('CTS'))
        print('#####', r.status_code, len(r.content), fn, r.url)
        print('   ', t[i:i + 900])
    except Exception as e:  # noqa: BLE001
        print('ERR', fn, e)
    time.sleep(1.5)
