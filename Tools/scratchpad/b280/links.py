# -*- coding: utf-8 -*-
"""Batch 280: fetch each candidate outside link and show its title and whether the expected words are on it.

    python scratchpad/b280/links.py      (run from Tools/)
"""
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
LINKS = [
    ('https://career.ucf.edu/el-overview/', ['co-op', 'internship']),
    ('https://abroad.ucf.edu/', ['abroad']),
    ('https://www.ucf.edu/financial-aid/apply/study-abroad/', ['study abroad']),
    ('https://writingandrhetoric.cah.ucf.edu/', ['writing']),
    ('https://cah.ucf.edu/writingrhetoric/', ['writing']),
    ('https://www.unf.edu/coas/math-stat/', ['mathematics']),
    ('https://www.tsc.fl.edu/', ['tallahassee']),
    ('https://science.nasa.gov/climate-change/', ['climate']),
    ('https://www.climate.gov/', ['climate']),
    ('https://www.ipcc.ch/report/ar6/syr/', ['synthesis']),
    ('https://openstax.org/details/books/writing-guide', ['writing']),
    ('https://ocw.mit.edu/courses/18-702-algebra-ii-spring-2011/', ['algebra']),
    ('https://ocw.mit.edu/courses/18-705-commutative-algebra-fall-2008/', ['commutative']),
    ('http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1009/Sections/1009.286.html',
     ['excess']),
    ('https://www.flsenate.gov/Laws/Statutes/2025/1007.25', ['general education']),
    ('https://www.flsenate.gov/Laws/Statutes/2025/1009.286', ['excess']),
    ('https://www.chipola.edu/', ['chipola']),
    ('https://www.cf.edu/', ['college']),
    ('https://uwf.edu/cassh/departments/english/', ['english']),
    ('https://catalog.uwf.edu/courseinformation/courses/enc/enc.pdf', []),
    ('https://www.bls.gov/ooh/media-and-communication/technical-writers.htm', ['technical writers']),
    ('https://www.bls.gov/ooh/media-and-communication/writers-and-authors.htm', ['writers']),
    ('https://www.bls.gov/ooh/math/mathematicians-and-statisticians.htm', ['mathematicians']),
    ('https://www.bls.gov/ooh/life-physical-and-social-science/atmospheric-scientists-including-meteorologists.htm',
     ['atmospheric']),
    ('https://www.bls.gov/ooh/life-physical-and-social-science/environmental-scientists-and-specialists.htm',
     ['environmental']),
    ('https://www.bls.gov/ooh/education-training-and-library/adult-literacy-and-ged-teachers.htm', ['literacy']),
    ('https://www.ams.org/', ['mathematical']),
    ('https://ncte.org/groups/cccc/', ['composition']),
]
for url, words in LINKS:
    try:
        r = requests.get(url, headers=H, timeout=30)
        body = r.text if 'pdf' not in r.headers.get('content-type', '') else ''
        t = re.search(r'<title[^>]*>(.*?)</title>', body, re.S | re.I)
        low = body.lower()
        print(r.status_code, len(r.content), url, '|', (t.group(1).strip()[:90] if t else ''), '|',
              {w: (w in low) for w in words}, '| final', r.url if r.url != url else '')
    except Exception as e:  # noqa: BLE001
        print('ERR', url, e)
