# -*- coding: utf-8 -*-
"""Batch 296: second round of probes (PBSC Simple Syllabus with a long timeout, DSC CTS index, EFSC)."""
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
src = open('scratchpad/b296/ss.py', encoding='utf-8').read().replace('timeout=60', 'timeout=200')
open('scratchpad/b296/ss_long.py', 'w', encoding='utf-8').write(src)
for s, q in [('pbsc', 'CTS 2301'), ('pbsc', 'CTS 2664'), ('mdc', 'CTS 2664'), ('tsc', 'CTS 2301')]:
    try:
        r = subprocess.run([sys.executable, 'scratchpad/b296/ss_long.py', s, q, '900'], capture_output=True, timeout=450,
                           encoding='utf-8', errors='replace')
        print('\n'.join((r.stdout + r.stderr[-200:]).splitlines()[:30]))
    except subprocess.TimeoutExpired:
        print('##', s, q, 'TIMEOUT')
r = subprocess.run([sys.executable, 'scratchpad/b296/fetch.py', '--grep', r'CTS ?23\d\d|CTS ?2664|CTS ?2371',
                    'https://daytonastate.smartcatalogiq.com/en/2026-2027/college-catalog/course-descriptions/cts-computer-science/2000',
                    'https://catalog.easternflorida.edu/course-descriptions/cts/',
                    'https://www.easternflorida.edu/academics/courses/cts2371/'],
                   capture_output=True, timeout=300, encoding='utf-8', errors='replace')
print(r.stdout[:6000], r.stderr[-300:])
