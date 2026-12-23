# -*- coding: utf-8 -*-
"""Batch 314: bodies of the saved catalogue pages, UCF's Kuali record, and Pensacola's CJE page.  python scratchpad/b314/more.py  (from Tools/)"""
import html
import io
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor

import requests

sys.stdout.reconfigure(encoding='utf-8')
P = 'scratchpad/b314/pages/'
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}


def rd(n):
    return io.open(P + n + '.html', encoding='utf-8', errors='replace').read()


def txt(s):
    s = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def after(s, key, n):
    t = txt(s)
    return t[max(t.rfind(key), 0):][:n]


def kuali():
    r = requests.get('https://ucf.kuali.co/api/v1/catalog/course/688b8960ddeb091644d2b1ca/B1eTUqydoO', headers=H, timeout=25)
    d = r.json()
    return txt(json.dumps({k: v for k, v in d.items() if not k.startswith('_')}, ensure_ascii=False))[:2200]


def pensacola():
    m = re.search(r'href="([^"]*/cje-[^"/]*)"', rd('p_7ff27b1d'), re.I)
    if not m:
        return 'no cje link'
    u = 'https://pensacolastate.smartcatalogiq.com' + m.group(1) + '/4000/cje-4694'
    r = requests.get(u, headers=H, timeout=25)
    return '%s %s %s' % (r.status_code, u, after(r.text, 'Catalog Links', 1200))


print('SSCF', after(rd('p_673d3658'), 'CNT4524 Mobile Security This', 1500))
print('CC', after(rd('p_7cca79cb'), 'Course Code: CTS 1110', 3000))
print('PHSC', after(rd('p_d7cdac62'), 'Catalog Links', 1000))
print('PBSC', after(rd('p_423785d9'), 'Catalog Links', 1200))
for m in re.finditer(r'CIS ?4367', txt(rd('p_c8eb5512'))):
    print('FAU', txt(rd('p_c8eb5512'))[max(0, m.start() - 200):m.start() + 700])
    break
with ThreadPoolExecutor(2) as ex:
    for j in [ex.submit(kuali), ex.submit(pensacola)]:
        try:
            print('==', j.result())
        except Exception as e:  # noqa: BLE001
            print('== ERR', e)
