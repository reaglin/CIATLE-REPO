# -*- coding: utf-8 -*-
"""Batch 278: list the PDF/DOC links on each page given.  python scratchpad/b278/links_on.py URL ...  (run from Tools/)"""
import re
import sys

import requests

for url in sys.argv[1:]:
    r = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 Chrome/130'}, timeout=40)
    print('##', r.status_code, url)
    for h in sorted(set(re.findall(r'href="([^"]+\.(?:pdf|docx?))"', r.text, re.I))):
        print('   ', h)
