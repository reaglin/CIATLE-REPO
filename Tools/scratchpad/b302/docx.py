# -*- coding: utf-8 -*-
"""Batch 302: fetch a .docx and print its text.  python scratchpad/b302/docx.py name.docx url [maxchars]"""
import html
import io
import re
import sys
import zipfile

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
name, url = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 6000
r = requests.get(url, headers=H, timeout=120)
print(r.status_code, len(r.content))
path = 'scratchpad/b302/pages/' + name
open(path, 'wb').write(r.content)
x = zipfile.ZipFile(path).read('word/document.xml').decode('utf-8')
x = re.sub(r'</w:p>', '\n', x)
t = html.unescape(re.sub(r'<[^>]+>', '', x))
t = re.sub(r'\n\s*\n+', '\n', t)
print(t[:mx])
