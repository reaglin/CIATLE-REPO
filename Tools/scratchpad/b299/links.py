# -*- coding: utf-8 -*-
"""Batch 299: fetch outside links and related catalogue pages, print a text excerpt of each.   python scratchpad/b299/links.py"""
import html
import re
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
DSC = 'https://daytonastate.smartcatalogiq.com/en/2026-2027/college-catalog/course-descriptions/cet-computer-electronic-tech/4000/'
U = [
    ('cet4860', DSC + 'cet4860', 'CET4860 '),
    ('aplus', 'https://www.comptia.org/en-us/certifications/a/', 'V15'),
    ('lpic1', 'https://www.lpi.org/our-certifications/lpic-1-overview/', 'LPIC-1'),
    ('sp80086', 'https://csrc.nist.gov/pubs/sp/800/86/final', 'Forensic'),
    ('uwf_msit', 'https://catalog.uwf.edu/graduate/informationtechnology/', 'Information Technology'),
    ('sp800-41', 'https://csrc.nist.gov/pubs/sp/800/41/r1/final', 'Firewall'),
]
for k, u, needle in U:
    try:
        r = requests.get(u, headers=H, timeout=60)
        s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
        i = t.find(needle)
        print('#####', k, r.status_code, len(r.content), r.url)
        print(t[max(0, i - 200):i + 900] if i >= 0 else t[:600])
    except Exception as e:  # noqa: BLE001
        print('#####', k, 'ERR', e)
    time.sleep(1)
