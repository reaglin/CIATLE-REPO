# -*- coding: utf-8 -*-
"""Batch 260: search a catalogue PDF's text (Flate streams; literal and hex strings) and print context.

    python -I scratchpad/b260_pdf.py scratchpad/b260dl/spc.pdf "OCE 2001L" [chars]

No dependencies. Hex strings are read as 1-byte or, if that is not readable, 2-byte codes; fonts with custom
encodings will not decode, and the script says how many streams it could read.
"""
import re
import sys
import zlib

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
data = open(sys.argv[1], 'rb').read()
needle = sys.argv[2]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 1500


def hexstr(h):
    h = re.sub(rb'\s', b'', h)
    if len(h) % 2:
        h += b'0'
    raw = bytes.fromhex(h.decode())
    if len(raw) % 2 == 0 and raw[::2].count(0) > len(raw) // 4:
        return raw.decode('utf-16-be', 'replace')
    return raw.decode('latin-1')


def strings(stream):
    out = []
    for blk in re.finditer(rb'BT(.*?)ET', stream, re.S):
        body = blk.group(1)
        parts = []
        for m in re.finditer(rb'\(((?:\\.|[^\\)])*)\)|<([0-9A-Fa-f\s]+)>|(T\*|Td|TD|\'|")', body):
            if m.group(1) is not None:
                s = re.sub(rb'\\([()\\])', rb'\1', m.group(1)).replace(b'\\n', b'')
                parts.append(s.decode('latin-1'))
            elif m.group(2) is not None:
                parts.append(hexstr(m.group(2)))
            else:
                parts.append(' ')
        out.append(''.join(parts))
    return '\n'.join(out)


texts, read = [], 0
for m in re.finditer(rb'stream\r?\n', data):
    start = m.end()
    end = data.find(b'endstream', start)
    try:
        raw = zlib.decompress(data[start:end])
    except Exception:
        continue
    if b'Tj' not in raw and b'TJ' not in raw:
        continue
    read += 1
    texts.append(strings(raw))
full = re.sub(r'[ \t]+', ' ', '\n'.join(texts))
print('text streams', read, 'chars', len(full))
SHIFT = 29  # some fonts store glyph ids = character code - 29 (CF, Hillsborough)
shifted = '--shift' in sys.argv
if shifted:
    needle = ''.join(chr(ord(ch) - SHIFT) if ch != ' ' else '' for ch in needle)


def show(s):
    if not shifted:
        return s
    return ''.join(chr(ord(ch) + SHIFT) if 0 < ord(ch) + SHIFT < 127 and ch not in '\n ' else ch for ch in s)


hits = [m.start() for m in re.finditer(re.escape(needle), full)]
print('matches', len(hits))
for h in hits[:6]:
    print('=====')
    print(show(full[max(0, h - 200):h + width]))
