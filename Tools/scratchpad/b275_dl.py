# -*- coding: utf-8 -*-
"""Batch 275: download a file into scratchpad/b275/ (its own folder).

    python scratchpad/b275_dl.py URL NAME      (run from Tools/)
"""
import os
import sys

import requests

os.makedirs(os.path.join('scratchpad', 'b275'), exist_ok=True)
r = requests.get(sys.argv[1], timeout=120, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130'})
path = os.path.join('scratchpad', 'b275', sys.argv[2])
open(path, 'wb').write(r.content)
print('HTTP', r.status_code, len(r.content), 'bytes ->', path)
