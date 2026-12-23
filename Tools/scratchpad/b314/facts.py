# -*- coding: utf-8 -*-
"""Batch 314: facts the guides quote, read from the saved pages, plus three small fetches.  python scratchpad/b314/facts.py  (from Tools/)"""
import html
import io
import re
import sys
from concurrent.futures import ThreadPoolExecutor

import pypdf
import requests

sys.stdout.reconfigure(encoding='utf-8')
P = 'scratchpad/b314/pages/p_'
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}


def txt(s):
    s = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def show(name, t, rx, n=3, w=350):
    print('##', name)
    last = -w
    for m in re.finditer(rx, t):
        if n and m.start() > last + w:
            print('   ..', t[max(0, m.start() - 100):m.start() + w])
            last, n = m.start(), n - 1


def page(h):
    return txt(io.open(P + h + '.html', encoding='utf-8', errors='replace').read())


def pdf(h, a, b):
    return re.sub(r'\s+', ' ', ' '.join((p.extract_text() or '') for p in pypdf.PdfReader(P + h + '.pdf').pages[a:b]))


def get(u):
    try:
        r = requests.get(u, headers=H, timeout=15)
        return u, r.status_code, txt(r.text)
    except Exception as e:  # noqa: BLE001
        return u, 'ERR', str(e)[:100]


raw = io.open(P + '3a41f220.html', encoding='utf-8', errors='replace').read()
show('A+ raw', re.sub(r'\s+', ' ', raw), r'220-\d{4}|Retire|retire', 5, 300)
show('IC3 report', pdf('69ab4239', 0, 12), r'[Tt]otal [Ll]osses|billion|859,|complaints received', 5, 300)
show('IC3 Florida', pdf('69ab4239', 12, 60), r'Florida', 5, 200)
show('NIJ', pdf('ab38434d', 0, 4), r'Electronic Crime|First Responders', 2, 300)
show('784.048', page('659a7565'), r'“Cyberstalk”', 2, 700)
show('815.06', page('c16b0e8c'), r'815\.06 Offenses', 1, 1100)
show('817.568', page('6a705f0d'), r'\(2\)\(a\)', 1, 500)
show('mobile top 10', page('faf27456'), r'M1|Improper Credential|2024', 3, 300)
show('A&A 1800-22', page('45e7b270'), r'Abstract', 1, 700)
show('800-124', page('ba5552ff'), r'Abstract', 1, 1100)
show('800-123', page('b4ef1f15'), r'Abstract', 1, 700)
show('MIT', page('23b3a113'), r'Computer Systems Security is|6\.858', 2, 500)
show('CIS', page('807fc0b6'), r'(?i)free|consensus', 3, 250)
show('Van Buren', page('2ae0f38e'), r'Held', 1, 500)
with ThreadPoolExecutor(5) as ex:
    for u, s, t in ex.map(get, ['https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro', 'https://en.wikipedia.org/wiki/CompTIA',
                                'https://www.justice.gov/criminal/criminal-ccips/reporting-computer-internet-related-or-intellectual-property-crime',
                                'https://docs.kernel.org/admin-guide/LSM/SELinux.html', 'https://www.cs.cmu.edu/~coda/']):
        print('==', s, u)
        show('', t, r'October 14, 2025|SELinux|220-120\d|Internet Crime', 2, 300)
