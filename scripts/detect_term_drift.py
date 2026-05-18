#!/usr/bin/env python3
"""Naive term drift helper.

Usage:
  python scripts/detect_term_drift.py term file1.txt file2.txt ...

Prints nearby usage snippets. A human or agent should interpret the drift.
"""
from pathlib import Path
import re
import sys

if len(sys.argv) < 3:
    print("Usage: detect_term_drift.py TERM file1 [file2 ...]", file=sys.stderr)
    sys.exit(2)

term = sys.argv[1]
pattern = re.compile(rf"(.{{0,80}}\b{re.escape(term)}\b.{{0,80}})", re.I | re.S)

for file in sys.argv[2:]:
    path = Path(file)
    text = path.read_text(encoding="utf-8")
    print(f"\n## {path}")
    matches = list(pattern.finditer(text))[:20]
    if not matches:
        print("No matches")
        continue
    for m in matches:
        snippet = " ".join(m.group(1).split())
        print(f"- {snippet}")
