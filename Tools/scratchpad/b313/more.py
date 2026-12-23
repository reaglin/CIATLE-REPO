# -*- coding: utf-8 -*-
"""Batch 313: bodies of smartcatalog course pages, and UCF's Kuali record.  python scratchpad/b313/more.py  (from Tools/)"""
import html
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor

import requests

sys.stdout.reconfigure(encoding='utf-8')
P = 'scratchpad/b313/pages/'
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}


def txt(s):
    s = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def tail(s):
    t = txt(s)
    return t[max(t.rfind('Catalog Links'), 0):][:1500]


def sub(page, base, cid):
    m = re.search(r'href="([^"]*/cis-[^"]*)"', open(P + page + '.html', encoding='utf-8').read(), re.I)
    if not m:
        return 'no cis link'
    u = base + m.group(1).rstrip('/') + cid
    r = requests.get(u, headers=H, timeout=25)
    return '%s %s %s' % (r.status_code, u, tail(r.text))


def kuali():
    r = requests.get('https://ucf.kuali.co/api/v1/catalog/course/688b8960ddeb091644d2b1ca/SJS6HI_Dt', timeout=25)
    d = r.json()
    return txt(json.dumps(dict((k, v) for k, v in d.items() if not k.startswith('_')), ensure_ascii=False))[:1800]


for f in ('p_d97469c5', 'p_04a88b4f'):
    print('##', f, tail(open(P + f + '.html', encoding='utf-8').read()))
with ThreadPoolExecutor(3) as ex:
    jobs = [ex.submit(kuali),
            ex.submit(sub, 'p_7ff27b1d', 'https://pensacolastate.smartcatalogiq.com', '/4000/cis-4253'),
            ex.submit(sub, 'p_df07494c', 'https://daytonastate.smartcatalogiq.com', '/2000/cis2350')]
    for j in jobs:
        try:
            print('==', j.result())
        except Exception as e:  # noqa: BLE001
            print('== ERR', e)
