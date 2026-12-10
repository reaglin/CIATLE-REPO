"""Batch 296: copy the b295 helper scripts into b296 with paths rewritten."""
import io

for f in ('ss.py', 'runss.py', 'fetch.py', 'base.py', 'live.py'):
    s = io.open('scratchpad/b295/' + f, encoding='utf-8').read().replace('b295', 'b296').replace('Batch 295', 'Batch 296')
    io.open('scratchpad/b296/' + f, 'w', encoding='utf-8').write(s)
print('ok')
