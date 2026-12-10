# -*- coding: utf-8 -*-
"""Batch 299: fetch the batch's catalogue pages into scratchpad/b299/pages/.   python scratchpad/b299/fetchall.py (from Tools/)"""
import os
import sys
import time

import requests

H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
PESC = 'https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/cts-computer-technology-and-skills/'
DSC = 'https://daytonastate.smartcatalogiq.com/en/2026-2027/college-catalog/course-descriptions/'
URLS = {
    'efsc_cts.html': 'https://catalog.easternflorida.edu/course-descriptions-information/cts/',
    'pesc_cts2106c.html': PESC + '2000/cts-2106c',
    'dsc_cet.html': DSC + 'cet-computer-engineering-technology/',
    'dsc_cet4885.html': DSC + 'cet-computer-engineering-technology/4000/cet4885',
    'uwf_cet.pdf': 'https://catalog.uwf.edu/courseinformation/courses/cet/cet.pdf',
    'uwf_cet.html': 'https://catalog.uwf.edu/courseinformation/courses/cet/',
    'ca_polk_cts1132c.html': 'https://campusanswers.pages.dev/polk/courses/cts1132c',
    'ca_sjr_cts1387.html': 'https://campusanswers.pages.dev/sjr/courses/cts1387',
    'ca_sjrstate_cts1387.html': 'https://campusanswers.pages.dev/sjrstate/courses/cts1387',
    'ca_dsc_cet4885.html': 'https://campusanswers.pages.dev/dsc/courses/cet4885',
    'ca_nfc_cts1106c.html': 'https://campusanswers.pages.dev/nfc/courses/cts1106c',
}
os.makedirs('scratchpad/b299/pages', exist_ok=True)
only = set(sys.argv[1:])
for fn, u in URLS.items():
    if only and fn not in only:
        continue
    try:
        r = requests.get(u, headers=H, timeout=90)
        open('scratchpad/b299/pages/' + fn, 'wb').write(r.content)
        print(r.status_code, len(r.content), fn, u)
    except Exception as e:  # noqa: BLE001
        print('ERR', fn, e)
    time.sleep(1.5)
