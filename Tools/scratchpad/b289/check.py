# -*- coding: utf-8 -*-
"""Batch 289: count key phrases on the saved outside pages.  python scratchpad/b289/check.py (from Tools/)"""
import html
import io
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
CHECKS = {
    'd2l': ['Recommender Systems', 'Natural Language Processing', 'Computer Vision', 'Generative Adversarial', 'Attention'],
    'owaspllm': ['Prompt Injection', 'LLM Top 10 for 2026', 'Insecure Output', 'Improper Output Handling'],
    'copilot': ['code completion', 'coding agent', 'pull request', 'review'],
    'fastai': ['free', 'Jupyter', 'Kaggle', 'no special', 'prerequisite'],
    'hf': ['free', 'Transformers', 'fine-tun'],
    'hfdiff': ['free', 'Diffusers'],
}
for n, keys in CHECKS.items():
    t = open('scratchpad/b286/dl/b289_' + n, encoding='utf-8', errors='replace').read()
    t = re.sub(r'(?s)<(script|style).*?</\1>', ' ', t)
    s = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)))
    print('##', n)
    for k in keys:
        i = s.lower().find(k.lower())
        print('  ', k, '->', s[max(0, i - 80):i + 160] if i >= 0 else 'ABSENT')
