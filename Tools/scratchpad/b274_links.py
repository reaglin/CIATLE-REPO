# -*- coding: utf-8 -*-
"""Batch 274: fetch each candidate outside link and print its status and the start of its main text.

    python scratchpad/b274_links.py      (run from Tools/)
"""
import html as H
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0 Safari/537.36'}
URLS = sys.argv[1:] or [
    'https://courses.vccs.edu/courses/ELE141-DCandACMachines',
    'https://courses.vccs.edu/courses/ELE211-ElectricalMachinesI',
    'https://courses.vccs.edu/courses/ELE148-PowerDistributionSystems',
    'https://courses.vccs.edu/courses/ELE225-ElectricalControlSystems',
    'https://courses.vccs.edu/courses/ELE159-ElectricalMotors',
    'https://courses.vccs.edu/courses/ETR246-ElectronicMotorDrivesSystems',
    'https://courses.vccs.edu/courses/ELE156-ElectricalControlSystems',
    'https://ocw.mit.edu/courses/6-685-electric-machines-fall-2013/',
    'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147',
    'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178',
    'https://www.osha.gov/powered-industrial-trucks',
    'https://www.mhi.org/',
    'https://www.sae.org/standards/content/j3016_202104/',
    'https://ocw.mit.edu/courses/6-0002-introduction-to-computational-thinking-and-data-science-fall-2016/',
    'https://www.onetonline.org/link/summary/49-2092.00',
    'https://www.onetonline.org/link/summary/49-9041.00',
    'https://www.onetonline.org/link/summary/17-3024.01',
    'https://www.onetonline.org/link/summary/49-2095.00',
    'https://www.onetonline.org/link/summary/51-8013.00',
    'https://www.onetonline.org/link/summary/43-5071.00',
    'https://www.onetonline.org/link/summary/53-7051.00',
    'https://www.onetonline.org/link/summary/17-3023.00',
    'https://www.onetonline.org/link/summary/15-2051.00',
    'https://www.onetonline.org/link/summary/49-2094.00',
    'https://www.onetonline.org/link/summary/47-2111.00',
    'https://www.onetonline.org/link/summary/49-9071.00',
]
for u in URLS:
    try:
        r = requests.get(u, headers=UA, timeout=40)
    except Exception as e:  # noqa: BLE001
        print('##', u, 'ERR', e)
        continue
    t = H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style|nav|header)[^>]*>.*?</\1>',
                                                                     ' ', r.text))))
    i = 0
    for key in ('Course Description', 'Bright Outlook', 'Median wages', 'Summary', 'Description'):
        j = t.find(key)
        if j > 0:
            i = j
            break
    print('##', r.status_code, u)
    print('  ', t[i:i + 700])
    if 'onetonline' in u:
        for k in ('Median wages', 'Projected growth', 'Projected job openings'):
            j = t.find(k)
            if j > 0:
                print('   >>', t[j:j + 200])
