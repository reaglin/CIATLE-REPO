"""Batch 260: download a catalogue PDF into scratchpad/b260dl/ (data only; never executed).

    python scratchpad/b260_dl.py URL NAME
"""
import os
import sys
import urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b260dl')
os.makedirs(OUT, exist_ok=True)
url, name = sys.argv[1], sys.argv[2]
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    data = urllib.request.urlopen(req, timeout=180).read()
except Exception as e:  # noqa: BLE001
    print('FAILED', url, e)
    sys.exit(0)
p = os.path.join(OUT, name)
open(p, 'wb').write(data)
print(p, len(data), data[:8])
