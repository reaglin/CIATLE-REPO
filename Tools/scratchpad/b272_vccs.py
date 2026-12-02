# -*- coding: utf-8 -*-
"""Batch 272: VCCS subject page -> course headers (code - title) matching a keyword, with the course-page link."""
import html as H
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
subj, kw = sys.argv[1], sys.argv[2]
r = requests.get('https://courses.vccs.edu/courses/' + subj, timeout=40, headers={'User-Agent': 'Mozilla/5.0'})
for href, txt in re.findall(r'<a[^>]+href="([^"]*/courses/%s\d+[^"]*)"[^>]*>(.*?)</a>' % subj, r.text, re.S):
    t = H.unescape(re.sub(r'<[^>]+>|\s+', ' ', txt)).strip()
    if re.search(kw, t, re.I):
        print(t, '|', href if href.startswith('http') else 'https://courses.vccs.edu' + href)
