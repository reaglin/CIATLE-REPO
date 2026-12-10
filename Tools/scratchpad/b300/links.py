# -*- coding: utf-8 -*-
"""Batch 300: fetch new outside links, print an excerpt around a key phrase.   python scratchpad/b300/links.py"""
import html
import re
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
U = [
    ('ccsp', 'https://www.isc2.org/certifications/ccsp', 'domain'),
    ('rhcsa', 'https://www.redhat.com/en/services/certification/rhcsa', 'EX200'),
    ('sp800-144', 'https://csrc.nist.gov/pubs/sp/800/144/final', 'Date Published'),
    ('sp800-145', 'https://csrc.nist.gov/pubs/sp/800/145/final', 'Date Published'),
    ('sp800-94', 'https://csrc.nist.gov/pubs/sp/800/94/final', 'Date Published'),
    ('sp800-125', 'https://csrc.nist.gov/pubs/sp/800/125/final', 'Date Published'),
    ('ccm', 'https://cloudsecurityalliance.org/research/cloud-controls-matrix', 'Cloud Controls Matrix'),
    ('samba', 'https://www.samba.org/', 'Samba'),
    ('cloudplus', 'https://www.comptia.org/en-us/certifications/cloud/', 'V4'),
    ('ccna', 'https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html', 'CCNA'),
    ('chfi', 'https://www.eccouncil.org/train-certify/computer-hacking-forensic-investigator-chfi/', 'CHFI'),
    ('owasp', 'https://owasp.org/www-project-top-ten/', 'Top 10'),
    ('vsphere', 'https://techdocs.broadcom.com/us/en/vmware-cis/vsphere.html', 'vSphere'),
    ('rhel_docs', 'https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/', 'Red Hat Enterprise Linux'),
]
for k, u, needle in U:
    try:
        r = requests.get(u, headers=H, timeout=60)
        s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
        i = t.find(needle)
        print('#####', k, r.status_code, len(r.content), r.url)
        print(t[max(0, i - 200):i + 700] if i >= 0 else t[:500])
    except Exception as e:  # noqa: BLE001
        print('#####', k, 'ERR', e)
    time.sleep(1)
