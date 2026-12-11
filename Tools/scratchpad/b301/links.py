# -*- coding: utf-8 -*-
"""Batch 301: fetch outside links, print excerpts around key phrases.   python scratchpad/b301/links.py"""
import html
import re
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
U = [
    ('rhce', 'https://www.redhat.com/en/services/certification/rhce', ['EX294', 'Ansible', 'RHCSA']),
    ('rh294', 'https://www.redhat.com/en/services/training/rh294-red-hat-linux-automation-with-ansible', ['RH294', 'Ansible']),
    ('rh134', 'https://www.redhat.com/en/services/training/rh134-red-hat-system-administration-ii', ['RH134', 'logical']),
    ('rhcsa', 'https://www.redhat.com/en/services/certification/rhcsa', ['EX200', 'SELinux']),
    ('ansible', 'https://docs.ansible.com/', ['Ansible']),
    ('dod8140', 'https://public.cyber.mil/dod-8140/', ['8140', '8570']),
    ('secplus', 'https://www.comptia.org/en-us/certifications/security/', ['SY0-', 'Launch', 'retire']),
    ('lpi_le', 'https://www.lpi.org/our-certifications/linux-essentials-overview/', ['010-', 'version']),
    ('cissp', 'https://www.isc2.org/certifications/cissp', ['domain', 'five years', 'experience']),
    ('pmbok', 'https://www.pmi.org/standards/pmbok', ['PMBOK']),
]
for k, u, needles in U:
    try:
        r = requests.get(u, headers=H, timeout=60)
        s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
        print('#####', k, r.status_code, len(r.content), r.url)
        for n in needles:
            i = t.find(n)
            if i >= 0:
                print('  [%s]' % n, t[max(0, i - 200):i + 400])
    except Exception as e:  # noqa: BLE001
        print('#####', k, 'ERR', e)
    time.sleep(1)
