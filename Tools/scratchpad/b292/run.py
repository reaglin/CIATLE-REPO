# -*- coding: utf-8 -*-
"""Batch 290: run a Tools/ script with Tools/ as the working directory.
    python Tools/scratchpad/b290/run.py <script relative to Tools> [args...]"""
import os
import runpy
import sys

TOOLS = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(TOOLS)
sys.path.insert(0, TOOLS)
script = sys.argv[1]
sys.argv = [script] + sys.argv[2:]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
runpy.run_path(script, run_name='__main__')
