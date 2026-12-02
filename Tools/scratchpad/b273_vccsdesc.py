# -*- coding: utf-8 -*-
"""Batch 273: VCCS course pages -> the course description text, to confirm a similar-course link teaches the subject.

    python scratchpad/b273_vccsdesc.py ELE237-HumanMachineInterfaceSystems MEC140-IntroductiontoMechatronics
"""
import html as H
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for slug in sys.argv[1:]:
    r = requests.get('https://courses.vccs.edu/courses/' + slug, timeout=40, headers={'User-Agent': 'Mozilla/5.0'})
    t = H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ',
                                                                       r.text))))
    i = t.find('Search courses')
    print('##', r.status_code, slug, '|', t[i + 14:i + 600] if i >= 0 else t[1200:1600])
