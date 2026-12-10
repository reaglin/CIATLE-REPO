# -*- coding: utf-8 -*-
"""Batch 298: fetch a URL to a file.   python scratchpad/b298/fetch.py <url> <outfile>"""
import sys

import requests

H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
r = requests.get(sys.argv[1], headers=H, timeout=90)
open(sys.argv[2], 'wb').write(r.content)
print(r.status_code, len(r.content), r.headers.get('content-type'))
