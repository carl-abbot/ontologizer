#!/usr/bin/env python3
"""Naive candidate-term extractor for product ontology discovery.

Usage:
  python scripts/extract_candidate_terms.py path/to/input.txt

This script intentionally stays simple. It is meant to support discovery, not approve ontology terms.
"""
from pathlib import Path
import re
import sys
from collections import Counter

STOP = set("""
a an and are as at be but by can for from has have if in into is it its of on or our that the their this to with you your we will
""".split())

if len(sys.argv) != 2:
    print("Usage: extract_candidate_terms.py path/to/input.txt", file=sys.stderr)
    sys.exit(2)

text = Path(sys.argv[1]).read_text(encoding="utf-8")
terms = []

# Capitalized phrases, useful for product nouns.
for match in re.finditer(r"\b(?:[A-Z][a-zA-Z0-9]+(?:\s+[A-Z][a-zA-Z0-9]+){0,3})\b", text):
    phrase = match.group(0).strip()
    if phrase.lower() not in STOP and len(phrase) > 2:
        terms.append(phrase)

# Common noun-ish tokens as fallback.
for token in re.findall(r"\b[a-zA-Z][a-zA-Z0-9_-]{3,}\b", text):
    low = token.lower()
    if low not in STOP:
        terms.append(token)

for term, count in Counter(terms).most_common(100):
    print(f"{term}\t{count}")
