"""Batch 261: fetch catalogue pages and print the text after a key (longer window than b260_fetch.py).

    python scratchpad/b261_fetch.py URL KEY [CHARS]
"""
import html
import re
import ssl
import sys
import urllib.request

INSECURE = ssl.create_default_context()
INSECURE.check_hostname = False
INSECURE.verify_mode = ssl.CERT_NONE

url, key = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
try:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    ctx = INSECURE if "famu.edu" in url else None
    raw = urllib.request.urlopen(req, timeout=40, context=ctx).read().decode("utf-8", "replace")
except Exception as e:  # noqa: BLE001
    print(url, "FAILED", e)
    sys.exit(0)
t = re.sub(r"<script.*?</script>|<style.*?</style>", "", raw, flags=re.S)
t = html.unescape(re.sub(r"<[^>]+>", " ", t))
t = re.sub(r"\s+", " ", t)
ms = list(re.finditer(re.escape(key), t))
print("URL:", url, "hits", len(ms))
if ms:
    m = ms[-1]
    print(t[m.start():m.start() + n])
