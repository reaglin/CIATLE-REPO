# -*- coding: utf-8 -*-
"""Batch 277: fetch every outside link the guides cite; print status, final URL, page title and a window round KEY.

    python scratchpad/b277_links.py      (run from Tools/)
"""
import html
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130'}
ON = 'https://www.onetonline.org/link/summary/'
LINKS = [
    (ON + '15-2021.00', 'Median wages'), (ON + '15-2051.00', 'Median wages'), (ON + '15-2041.00', 'Median wages'),
    (ON + '25-1022.00', 'Median wages'), (ON + '25-2021.00', 'Median wages'), (ON + '17-3013.00', 'Median wages'),
    (ON + '17-3011.00', 'Median wages'), (ON + '17-3024.01', 'Median wages'), (ON + '49-9041.00', 'Median wages'),
    (ON + '13-1082.00', 'Median wages'), (ON + '15-2031.00', 'Median wages'), (ON + '17-3026.00', 'Median wages'),
    (ON + '17-2141.00', 'Median wages'), (ON + '17-2072.00', 'Median wages'),
    ('https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/', '18.06'),
    ('https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/',
     '18.065'),
    ('https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/', '18.02'),
    ('https://openstax.org/details/books/calculus-volume-3', 'Calculus Volume 3'),
    ('https://ocw.mit.edu/courses/18-705-commutative-algebra-fall-2008/', 'Commutative'),
    ('https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/', 'Modern Algebra'),
    ('http://abstract.pugetsound.edu/', 'Abstract Algebra'),
    ('https://math.libretexts.org/Bookshelves/Linear_Algebra', 'Linear Algebra'),
    ('https://www.asq.org/cert/six-sigma-green-belt', 'Green Belt'),
    ('https://www.pmi.org/certifications/certified-associate-capm', 'CAPM'),
    ('https://www.automate.org/', 'Automat'),
    ('https://www.autodesk.com/certification/all-certifications', 'AutoCAD'),
    ('https://www.adda.org/', 'Design'),
    ('https://www.fl.fldoe.org/', 'Florida'),
    ('https://www.fldoe.org/teaching/certification/', 'Certification'),
    ('https://www.fau.edu/', 'Florida Atlantic'),
    ('https://www.ucf.edu/catalog/', 'Catalog'),
    ('https://catalog.ufl.edu/search/?P=MAS%204115', 'MAS 4115'),
    ('https://catalog.ufl.edu/UGRD/courses/mathematics/', 'MAS 4105'),
    ('https://www.unf.edu/coas/math-stat/', 'Math'),
    ('https://courses.spcollege.edu/description/ETI-2619/expopup', 'ETI 2619'),
    ('https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/ets-engineering/2000/ets2633c/', 'ETS2633C'),
    ('https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/etd-engineering-technology-drafting/2000/etd-2340',
     'ETD 2340'),
    ('https://www.chipola.edu/archived-course-syllabi/etd2340/', 'AutoCAD Level 2'),
    ('https://bulletin.fsu.edu/', 'Bulletin'),
    ('https://www.math.fsu.edu/', 'Mathematics'),
    ('https://math.fau.edu/', 'Mathematical'),
    ('https://www.sciences.ucf.edu/math/', 'Mathematics'),
]
for url, key in LINKS:
    try:
        r = requests.get(url, timeout=40, headers=UA)
        t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
        title = re.search(r'(?is)<title[^>]*>(.*?)</title>', r.text)
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
        i = t.find(key)
        print('##', r.status_code, url, '->', r.url if r.url != url else '=')
        print('   title:', html.unescape(title.group(1)).strip()[:120] if title else None)
        print('   ', key, '::', t[max(0, i - 80): i + 320] if i >= 0 else 'NOT FOUND')
    except Exception as e:  # noqa: BLE001
        print('##', 'ERR', url, e)
