#!/usr/bin/env python3
"""Lightweight validation for the Ontologizer package.

This checks that expected files exist and that SKILL.md has required metadata.
It does not validate ontology quality.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "SKILL.md",
    "references/ontology-principles.md",
    "references/concept-types.md",
    "references/modeling-patterns.md",
    "references/ai-readiness.md",
    "references/governance.md",
    "references/anti-overengineering.md",
    "references/workflows.md",
    "references/ontology-visualization-beta.md",
    "templates/concept-card.md",
    "templates/concept-comparison.md",
    "templates/terminology-entry.md",
    "templates/feature-ontology-review.md",
    "templates/interface-semantic-review.md",
    "templates/ai-readiness-review.md",
    "templates/term-drift-report.md",
    "templates/ontology-pruning-recommendation.md",
    "templates/quick-ontology-check.md",
    "templates/ontology-decision-record.md",
    "templates/ontology-visualization.md",
    "templates/ontology-visual-source.json",
    "eval/evaluation-prompts.md",
    "scripts/extract_candidate_terms.py",
    "scripts/detect_term_drift.py",
    "scripts/render_ontology_visualizer.py",
]

errors = []
for rel in REQUIRED:
    if not (ROOT / rel).exists():
        errors.append(f"Missing required file: {rel}")

skill = ROOT / "SKILL.md"
if skill.exists():
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---"):
        errors.append("SKILL.md must start with YAML frontmatter")
    if not re.search(r"^name:\s*ontologizer\s*$", text, re.M):
        errors.append("SKILL.md frontmatter must include name: ontologizer")
    if not re.search(r"^description:\s*.+", text, re.M):
        errors.append("SKILL.md frontmatter must include description")

if errors:
    print("Validation failed:")
    for e in errors:
        print(f"- {e}")
    sys.exit(1)

print("Validation passed.")
