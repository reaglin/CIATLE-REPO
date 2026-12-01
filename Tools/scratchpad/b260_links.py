"""Batch 260: check outside links for the Where to Learn More sections; print status, title and opening text.

    python scratchpad/b260_links.py URL [URL ...]
"""
import html
import re
import sys
import urllib.request

for url in sys.argv[1:]:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        resp = urllib.request.urlopen(req, timeout=40)
        raw = resp.read().decode("utf-8", "replace")
        final = resp.geturl()
    except Exception as e:  # noqa: BLE001
        print("FAIL", url, e)
        continue
    title = re.search(r"<title[^>]*>(.*?)</title>", raw, re.S | re.I)
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", raw, flags=re.S)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    m = re.search(r"(Course Description|Description|Overview|About)", t)
    start = m.start() if m else 0
    print("OK  ", url, "->", final if final != url else "", "| len", len(t))
    print("     TITLE:", html.unescape(title.group(1)).strip()[:150] if title else "-")
    print("     TEXT:", t[start:start + 500])
