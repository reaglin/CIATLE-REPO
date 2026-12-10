# -*- coding: utf-8 -*-
"""Batch 299: probe Daytona State catalogue years and mirrors for CET 4885.   python scratchpad/b299/dsc.py (from Tools/)"""
import time

import requests

H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
U = []
for y in ('2023-2024', '2022-2023', '2021-2022', '2019-2020'):
    U.append(('dsc_%s.html' % y, 'https://daytonastate.smartcatalogiq.com/en/%s/college-catalog/course-descriptions/'
              'cet-computer-electronic-tech/4000/cet4885' % y))
U += [('dsc_cet4884.html', 'https://daytonastate.smartcatalogiq.com/en/2026-2027/college-catalog/course-descriptions/'
       'cet-computer-electronic-tech/4000/cet4884'),
      ('ca_daytonastate.html', 'https://campusanswers.pages.dev/daytonastate/courses/cet4885'),
      ('ca_daytona.html', 'https://campusanswers.pages.dev/daytona/courses/cet4885')]
for fn, u in U:
    try:
        r = requests.get(u, headers=H, timeout=90)
        open('scratchpad/b299/pages/' + fn, 'wb').write(r.content)
        print(r.status_code, len(r.content), fn, u)
    except Exception as e:  # noqa: BLE001
        print('ERR', fn, e)
    time.sleep(1)
