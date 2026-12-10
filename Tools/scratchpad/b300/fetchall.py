# -*- coding: utf-8 -*-
"""Batch 300: fetch the batch's catalogue pages into scratchpad/b300/pages/.   python scratchpad/b300/fetchall.py [names] (from Tools/)"""
import os
import sys
import time

import requests

H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
CA = 'https://campusanswers.pages.dev/'
URLS = {
    'spc_cts2312.html': 'https://courses.spcollege.edu/description/CTS-2312/expopup',
    'ca_polk_cts2312c.html': CA + 'polk/courses/cts2312c',
    'ca_polk_cts2376c.html': CA + 'polk/courses/cts2376c',
    'gcsc_cts.html': 'https://www.gulfcoast.edu/catalog/current/courses/cts/index.html',
    'vc_cts.html': 'https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/cts/',
    'ssc_cts2371c.html': 'https://www.seminolestate.edu/catalog/courses/cts2371c',
    'ca_tsc_cts2381.html': CA + 'tsc/courses/cts2381',
    'ca_santafe_cts2858.html': CA + 'santafe/courses/cts2858',
    'ca_sfc_cts2858.html': CA + 'sfc/courses/cts2858',
    'ca_hc_cts2333.html': CA + 'hc/courses/cts2333',
}
os.makedirs('scratchpad/b300/pages', exist_ok=True)
only = set(sys.argv[1:])
for fn, u in URLS.items():
    if only and fn not in only:
        continue
    try:
        r = requests.get(u, headers=H, timeout=90)
        open('scratchpad/b300/pages/' + fn, 'wb').write(r.content)
        print(r.status_code, len(r.content), fn, r.url)
    except Exception as e:  # noqa: BLE001
        print('ERR', fn, e)
    time.sleep(1.5)
