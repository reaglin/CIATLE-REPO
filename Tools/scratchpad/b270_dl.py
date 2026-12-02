# -*- coding: utf-8 -*-
"""Batch 270: download a file into scratchpad/b270dl/.  python scratchpad/b270_dl.py URL NAME"""
import os
import sys

import requests

os.makedirs('scratchpad/b270dl', exist_ok=True)
r = requests.get(sys.argv[1], timeout=120, headers={'User-Agent': 'Mozilla/5.0'})
with open(os.path.join('scratchpad/b270dl', sys.argv[2]), 'wb') as f:
    f.write(r.content)
print(r.status_code, len(r.content))
