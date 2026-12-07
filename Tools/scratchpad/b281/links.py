# -*- coding: utf-8 -*-
"""Batch 281: fetch every outside link the guides use and print status, final URL and the page title / a phrase.

    python scratchpad/b281/links.py      (run from Tools/)
"""
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                    'Chrome/124.0 Safari/537.36'}
LINKS = [
    ('https://www.ucf.edu/financial-aid/apply/study-abroad/', 'abroad'),
    ('https://career.ucf.edu/el-overview/', 'Experiential'),
    ('https://www.ams.org/home/page', 'Mathematical'),
    ('https://ocw.mit.edu/courses/18-702-algebra-ii-spring-2011/', 'Algebra'),
    ('https://ocw.mit.edu/courses/18-705-commutative-algebra-fall-2008/', 'Commutative'),
    ('https://www.flsenate.gov/Laws/Statutes/2025/1009.286', 'excess'),
    ('https://catalog.ufl.edu/search/?P=MAS%207396', 'MAS 7396'),
    ('https://math.ufl.edu/', 'Mathematics'),
    ('https://www.math.fau.edu/', 'Mathematical'),
    ('https://catalog.fgcu.edu/courses/mas/mas.pdf', None),
    ('https://www.fgcu.edu/cas/departments/mathematicsandstatistics/', 'Mathematics'),
    ('https://www.math.fsu.edu/', 'Mathematics'),
    ('https://sciences.ucf.edu/math/', 'Mathemat'),
    ('https://www.fau.edu/artsandletters/music/', 'Music'),
    ('https://web.stanford.edu/~boyd/vmls/', 'Least Squares'),
    ('https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/',
     'Matrix Methods'),
    ('https://www.loc.gov/collections/jazz-on-the-air/', 'Jazz'),
    ('https://honors.ucf.edu/', 'Honors'),
]
for url, phrase in LINKS:
    try:
        r = requests.get(url, headers=UA, timeout=40, allow_redirects=True)
    except Exception as e:  # noqa: BLE001
        print('ERR ', url, e)
        continue
    m = re.search(r'<title[^>]*>(.*?)</title>', r.text if 'html' in (r.headers.get('content-type') or '') else '',
                  re.S | re.I)
    title = re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''
    found = (phrase.lower() in r.text.lower()) if phrase and r.text else None
    print(r.status_code, len(r.content), 'phrase' if found else ('NO-PHRASE' if phrase else ''), '|', url,
          '->' if r.url != url else '', r.url if r.url != url else '', '|', title[:90])
