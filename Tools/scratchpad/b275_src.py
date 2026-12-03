# -*- coding: utf-8 -*-
"""Batch 275: print the official 'Source' link a CampusAnswers mirror page points to.

    python scratchpad/b275_src.py URL [URL ...]      (run from Tools/)
"""
import re
import sys

import requests

for u in sys.argv[1:]:
    t = requests.get(u, timeout=30).text
    print(u, re.findall(r'href="(https?://[^"]+)"', t)[-6:])
