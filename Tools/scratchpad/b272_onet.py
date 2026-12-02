# -*- coding: utf-8 -*-
"""Batch 272: O*NET summary pages: title, median wage and projected growth for the given SOC codes.

    python scratchpad/b272_onet.py 19-5012.00 17-3013.00      (run from Tools/)
"""
import html as H
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0 Safari/537.36'}
for soc in sys.argv[1:]:
    u = 'https://www.onetonline.org/link/summary/' + soc
    r = requests.get(u, headers=UA, timeout=40)
    t = H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', r.text)))
    title = re.search(r'<title[^>]*>(.*?)</title>', r.text, re.S | re.I)
    print('##', soc, r.status_code, (H.unescape(title.group(1)).strip() if title else '')[:90])
    for k in ('Median wages', 'Projected growth', 'Projected job openings'):
        m = re.search(re.escape(k) + r'.{0,110}', t)
        print('   ', m.group(0) if m else k + ': not found')
