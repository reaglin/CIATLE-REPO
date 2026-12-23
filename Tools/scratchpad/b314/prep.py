# -*- coding: utf-8 -*-
"""Batch 314: derive fetch, twins, linkcheck, send_base and verify from batch 313's scripts.  python scratchpad/b314/prep.py  (from Tools/)"""
import io
import re

S, D = 'scratchpad/b313/', 'scratchpad/b314/'
IDS = 'CIS4622 CNT4524 CJE4694 CIS4367 CTS1110'
OLD = 'CIS4200 CIS4253 CIS4365 CIS4364 CIS4203 CIS2352 CIS2381 CIS1531 CIS2350 CIS2772'
TITLES = """TITLES = {'CIS4622': 'Hands-On Cybersecurity', 'CNT4524': 'Mobile Security', 'CJE4694': 'Cyber Crime',
          'CIS4367': 'Operating Systems Security', 'CTS1110': 'Microcomputer Operating Systems'}
"""
RX = """RX = re.compile(r'MOBILE.*SECUR|SECUR.*MOBILE|WIRELESS.*SECUR|CYBER ?-?CRIME|COMPUTER CRIME|HANDS.?ON.*(SECUR|CYBER)|OPERATING SYSTEM|'
                r'COMPUTER SECURITY|SYSTEMS? SECURITY|HOST SECUR|HARDENING|CYBER ?SECURITY (LAB|PRACT|CAPST)|WINDOWS (CLIENT|DESKTOP|OPERAT)|A\\+')
"""
for f in ('fetch', 'twins', 'linkcheck', 'send_base', 'verify'):
    t = io.open(S + f + '.py', encoding='utf-8').read().replace('313', '314').replace(OLD, IDS).replace('ten drafts', 'five drafts')
    t = t.replace('CIS ?-?(4200|4253|4365|4364|4203|2352|2381|1531|2350|2772)', '(CIS ?-?(4622|4367)|CNT ?-?4524|CJE ?-?4694|CTS ?-?1110)')
    t = re.sub(r"RX = re\.compile\(.*?ASSURANCE'\)\n", lambda m: RX, t, flags=re.S)
    t = re.sub(r"TITLES = \{.*?\}\n", lambda m: TITLES, t, flags=re.S)
    io.open(D + f + '.py', 'w', encoding='utf-8').write(t)
    print(f, len(t))
