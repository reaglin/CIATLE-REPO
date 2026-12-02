# -*- coding: utf-8 -*-
"""Batch 271: rows of docs/All_StatewideInventory.xlsx whose course code (column D) is one of the given codes.

    python scratchpad/b271_inv.py "ETS 1633" "ETS 2676"      (run from Tools/)
"""
import io
import sys

import openpyxl

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
want = set(sys.argv[1:])
wb = openpyxl.load_workbook('../docs/All_StatewideInventory.xlsx', read_only=True)
for ws in wb.worksheets:
    for row in ws.iter_rows(values_only=True):
        code = row[3].strip() if len(row) > 3 and isinstance(row[3], str) else ''
        if code in want:
            print([v for v in row if v not in (None, '', '  ')])
            print()
