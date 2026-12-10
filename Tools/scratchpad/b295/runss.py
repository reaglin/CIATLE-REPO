# -*- coding: utf-8 -*-
"""Batch 295: run ss.py over every carrier site.   python scratchpad/b295/runss.py"""
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

JOBS = [('chipola', 'CTS 1111'), ('gulfcoast', 'CTS 1111'), ('mdc', 'CTS 1111'),
        ('broward', 'CTS 1134C'), ('valenciacollege', 'CTS 1134C'),
        ('irsc', 'CTS 2106'), ('nwfsc', 'CTS 2314C'),
        ('fsw', 'CTS 2317'), ('sfcollege', 'CTS 2317')]
if len(sys.argv) > 1:
    JOBS = [tuple(a.split('|')) for a in sys.argv[1:]]
for s, q in JOBS:
    try:
        r = subprocess.run([sys.executable, 'scratchpad/b295/ss.py', s, q, '900'], capture_output=True, timeout=120,
                           encoding='utf-8', errors='replace')
        print('\n'.join((r.stdout + r.stderr[-300:]).splitlines()[:40]))
    except subprocess.TimeoutExpired:
        print('##', s, q, 'TIMEOUT')
