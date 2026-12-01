"""Batch 260: fetch catalogue pages and print the text around given keys.

    python scratchpad/b260_fetch.py URL "ETM 3312" ...

catalog.famu.edu has an incomplete certificate chain; for that host only, verification is off
(public catalogue text, read only).
"""
import html
import os
import re
import ssl
import sys
import urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "b260")
os.makedirs(OUT, exist_ok=True)

INSECURE = ssl.create_default_context()
INSECURE.check_hostname = False
INSECURE.verify_mode = ssl.CERT_NONE

url = sys.argv[1]
keys = sys.argv[2:]
try:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    ctx = INSECURE if "famu.edu" in url else None
    raw = urllib.request.urlopen(req, timeout=40, context=ctx).read().decode("utf-8", "replace")
except Exception as e:  # noqa: BLE001
    print(url, "FAILED", e)
    sys.exit(0)
fn = re.sub(r"[^A-Za-z0-9]+", "_", url)[-80:] + ".html"
with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
    f.write(raw)
t = re.sub(r"<script.*?</script>|<style.*?</style>", "", raw, flags=re.S)
t = html.unescape(re.sub(r"<[^>]+>", " ", t))
t = re.sub(r"\s+", " ", t)
print("URL:", url, "len", len(raw), "text", len(t))
if not keys:
    print(t[:3000])
for k in keys:
    for m in list(re.finditer(re.escape(k), t))[:2]:
        print("--", k, "@", m.start())
        print(t[max(0, m.start() - 50):m.start() + 1300])
