# -*- coding: utf-8 -*-
"""Batch 300: look for Santa Fe College's CTS 2858 (mirror index, Simple Syllabus variants).   python scratchpad/b300/sfc.py (from Tools/)"""
import re
import sys

import requests

sys.stdout.reconfigure(encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
r = requests.get('https://campusanswers.org/santafe/', headers=H, timeout=90)
print('santafe home', r.status_code, len(r.text))
links = sorted(set(re.findall(r'href="(/santafe/[^"]+)"', r.text)))
print(len(links), links[:30])
for u in links:
    if 'json' in u or 'llms' in u:
        j = requests.get('https://campusanswers.org' + u, headers=H, timeout=90)
        print(u, j.status_code, len(j.text))
        for m in re.finditer(r'(?i)cts ?2858|cts ?23\d\d|internet security', j.text):
            print('   ', j.text[max(0, m.start() - 150):m.start() + 300].replace('\n', ' '))
for q in ('CTS2858', 'Internet Security'):
    s = requests.get('https://sfcollege.simplesyllabus.com/api2/doc-library-search?search=' + q, headers=H, timeout=200).json()['items']
    print('ss', q, [(i['title'], i.get('term_name')) for i in s][:10])
