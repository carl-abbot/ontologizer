#!/usr/bin/env python3
"""Render a beta ontology visualizer from a separate JSON source file.

The generated HTML is a view, not the source of truth. Keep product ontology
facts in concept cards, relationship indexes, or approved product docs; derive
this JSON from those sources and regenerate the HTML when the source changes.

Usage:
  python scripts/render_ontology_visualizer.py source.json output.html
"""
from __future__ import annotations

from datetime import datetime, timezone
from html import escape
from pathlib import Path
import json
import re
import sys

DEFAULT_COLORS = ["#2563eb", "#16a34a", "#9333ea", "#ea580c", "#0891b2", "#be123c", "#4f46e5", "#65a30d"]


def slug(value: str | None) -> str:
    value = re.sub(r"[^a-zA-Z0-9_ -]", "", str(value or "")).strip().lower()
    value = re.sub(r"[\s-]+", "_", value)
    if not value or value[0].isdigit():
        value = f"x_{value}"
    return value


def mermaid_id(value: str | None) -> str:
    return slug(value)


def lighten(hex_color: str, amount: float = 0.86) -> str:
    color = hex_color.strip().lstrip("#")
    if len(color) != 6:
        return "#f8fafc"
    try:
        r, g, b = int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16)
    except ValueError:
        return "#f8fafc"
    r = round(r + (255 - r) * amount)
    g = round(g + (255 - g) * amount)
    b = round(b + (255 - b) * amount)
    return f"#{r:02x}{g:02x}{b:02x}"


def node_label(name: str | None) -> str:
    return re.sub(r"[\[\]{}<>|]", "", str(name or "Concept")).strip() or "Concept"


def load_source(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data.get("concepts"), list):
        raise ValueError("source must include concepts: []")
    if not isinstance(data.get("relationships"), list):
        raise ValueError("source must include relationships: []")
    return data


def palette_for(data: dict) -> dict[str, str]:
    palette = dict(data.get("palette") or {})
    domains: list[str] = []
    for concept in data.get("concepts", []):
        domain = concept.get("domain") or "General"
        if domain not in domains:
            domains.append(domain)
    for i, domain in enumerate(domains):
        palette.setdefault(domain, DEFAULT_COLORS[i % len(DEFAULT_COLORS)])
    return palette


def build_mermaid(data: dict, palette: dict[str, str]) -> str:
    concepts = data["concepts"]
    relationships = data["relationships"]
    concept_ids = {mermaid_id(c.get("id") or c.get("name")) for c in concepts}
    hero_id = data.get("map", {}).get("hero") or next((c.get("id") for c in concepts if c.get("hero")), None)
    domains: dict[str, list[dict]] = {}
    for concept in concepts:
        domains.setdefault(concept.get("domain") or "General", []).append(concept)
    if hero_id:
        hero_domain = next((c.get("domain") or "General" for c in concepts if c.get("id") == hero_id), None)
        if hero_domain and hero_domain in domains:
            domains = {hero_domain: domains[hero_domain], **{k: v for k, v in domains.items() if k != hero_domain}}

    # Conservative Mermaid: no YAML frontmatter in generated HTML. Browser-rendered
    # Mermaid blocks are more reliable when config is passed to mermaid.initialize().
    direction = data.get("map", {}).get("direction") or "LR"
    if direction not in {"LR", "TD"}:
        direction = "LR"
    lines = [f"flowchart {direction}", "  %% Beta ontology map: generated view, not source of truth."]

    for domain, items in domains.items():
        group_id = f"domain_group_{slug(domain)}"
        lines.append(f"  subgraph {group_id}[{node_label(domain)}]")
        for concept in items:
            cid = mermaid_id(concept.get("id") or concept.get("name"))
            label = node_label(concept.get('name') or cid)
            if concept.get("id") == hero_id or concept.get("hero"):
                label = f"★ {label}"
            lines.append(f"    {cid}[{label}]")
        lines.append("  end")
        lines.append("")

    for rel in relationships:
        from_id = mermaid_id(rel.get("from"))
        to_id = mermaid_id(rel.get("to"))
        if not from_id or not to_id:
            continue
        label = node_label(rel.get("relationship") or "relates to")
        # Use the plain labelled arrow for maximum Mermaid compatibility.
        # Relationship kind/status are shown in the label, cards, and index instead
        # of relying on renderer-sensitive edge styling.
        lines.append(f"  {from_id} -->|{label}| {to_id}")

    lines.append("")
    for domain, color in palette.items():
        class_name = f"domain_{slug(domain)}"
        group_id = f"domain_group_{slug(domain)}"
        lines.append(f"  classDef {class_name} fill:{lighten(color, 0.88)},stroke:{color},stroke-width:2px,color:#0f172a;")
        lines.append(f"  style {group_id} fill:{lighten(color, 0.94)},stroke:{lighten(color, 0.35)},stroke-width:1.5px;")
        ids = [mermaid_id(c.get("id") or c.get("name")) for c in domains.get(domain, [])]
        ids = [i for i in ids if i in concept_ids]
        if ids:
            lines.append(f"  class {','.join(ids)} {class_name};")
    if hero_id:
        hero_mid = mermaid_id(hero_id)
        lines.append("  classDef heroConcept stroke-width:4px,font-weight:bold;")
        lines.append(f"  class {hero_mid} heroConcept;")
    return "\n".join(lines)


def badge(text: str | None, cls: str = "") -> str:
    if not text:
        return ""
    klass = f" badge {cls}" if cls else "badge"
    return f'<span class="{klass}">{escape(str(text))}</span>'


def build_html(data: dict, source_path: Path, palette: dict[str, str], mermaid: str) -> str:
    title = data.get("title") or "Ontology visual map"
    purpose = data.get("purpose") or "Shows important product concepts and how they relate."
    audience = data.get("audience") or "Product owners and product teams"
    source = data.get("source") or {}
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    concepts = data.get("concepts", [])
    relationships = data.get("relationships", [])
    concept_by_id = {c.get("id"): c for c in concepts}

    def concept_name(cid: str | None) -> str:
        return concept_by_id.get(cid or "", {}).get("name") or str(cid or "")

    def domain_for(cid: str | None) -> str:
        return concept_by_id.get(cid or "", {}).get("domain") or "General"

    concept_terms = []
    for concept in concepts:
        name = concept.get("name")
        if name:
            concept_terms.append((str(name), concept.get("id"), domain_for(concept.get("id"))))
    concept_terms.sort(key=lambda item: len(item[0]), reverse=True)

    def concept_ref(name: str, cid: str | None = None, domain: str | None = None) -> str:
        ref_domain = domain or domain_for(cid)
        return f'<span class="concept-ref domain-{slug(ref_domain)}">{escape(name)}</span>'

    def render_inline(text_value: str | None) -> str:
        raw = str(text_value or "")
        if not raw:
            return ""
        matches = []
        occupied: list[tuple[int, int]] = []
        for name, cid, domain in concept_terms:
            pattern = re.compile(r"(?<![A-Za-z0-9])" + re.escape(name) + r"(?![A-Za-z0-9])")
            for match in pattern.finditer(raw):
                span = match.span()
                if any(not (span[1] <= used[0] or span[0] >= used[1]) for used in occupied):
                    continue
                occupied.append(span)
                matches.append((span[0], span[1], match.group(0), cid, domain))
        matches.sort()
        out = []
        pos = 0
        for start, end, label, cid, domain in matches:
            out.append(escape(raw[pos:start]))
            out.append(concept_ref(label, cid, domain))
            pos = end
        out.append(escape(raw[pos:]))
        return "".join(out)

    palette_css = "\n".join(
        f".domain-{slug(domain)}{{--domain:{color};--domain-soft:{lighten(color, 0.90)};--domain-mid:{lighten(color, 0.78)};}}"
        for domain, color in palette.items()
    )
    legend_items = "\n".join(
        f'<li><span class="swatch" style="background:{escape(color)}"></span><span>{escape(domain)}</span></li>'
        for domain, color in palette.items()
    )

    connected: dict[str | None, list[dict]] = {c.get("id"): [] for c in concepts}
    for r in relationships:
        if r.get("from") in connected:
            connected[r.get("from")].append({"dir": "out", **r})
        if r.get("to") in connected:
            connected[r.get("to")].append({"dir": "in", **r})

    hero_id = data.get("map", {}).get("hero") or next((c.get("id") for c in concepts if c.get("hero")), None)
    display_concepts = sorted(concepts, key=lambda item: (0 if item.get("id") == hero_id or item.get("hero") else 1, item.get("domain") or "", item.get("name") or ""))

    concept_cards: list[str] = []
    for c in display_concepts:
        cid = c.get("id")
        domain = c.get("domain") or "General"
        extra_badges = ", ".join(str(b) for b in (c.get("badges") or [])) or "None"

        links = []
        for rel in connected.get(cid, [])[:5]:
            other_id = rel.get("to") if rel.get("dir") == "out" else rel.get("from")
            other_domain = domain_for(other_id)
            if rel.get("dir") == "out":
                label = f"{rel.get('relationship', 'relates to')} → {concept_name(other_id)}"
            else:
                label = f"{concept_name(other_id)} → {rel.get('relationship', 'relates to')}"
            links.append(f'<span class="rel-chip domain-{slug(other_domain)}">{escape(label)}</span>')
        links_html = "".join(links) or '<span class="muted">No relationships shown in this view.</span>'

        open_q = c.get("openQuestions") or []
        open_html = ""
        if open_q:
            open_html = '<div class="open"><strong>Open question:</strong> ' + render_inline("; ".join(open_q)) + "</div>"

        concept_cards.append(f"""
        <article class="card domain-{slug(domain)} {'hero-card' if cid == hero_id or c.get('hero') else ''}" id="concept-{escape(slug(cid or c.get('name') or 'concept'))}">
          <div class="card-accent"></div>
          <div class="card-head">
            <span class="domain-label">{escape(domain)}</span>
          </div>
          <h3>{escape(c.get('name') or cid or 'Concept')}</h3>
          <p class="definition">{render_inline(c.get('definition') or 'No definition supplied.')}</p>
          <div class="connected"><h4>Connected in this map</h4><div class="rel-chips">{links_html}</div></div>
          {open_html}
          <details class="card-meta">
            <summary>Details</summary>
            <dl>
              <dt>Domain</dt><dd>{escape(domain)}</dd>
              <dt>Type</dt><dd>{escape(c.get('type') or 'Not specified')}</dd>
              <dt>Status</dt><dd>{escape(c.get('status') or 'Not specified')}</dd>
              <dt>AI</dt><dd>{escape(c.get('aiReadiness') or 'Not specified')}</dd>
              <dt>Tags</dt><dd>{escape(extra_badges)}</dd>
              <dt>Owner</dt><dd>{escape(c.get('owner') or 'Open')}</dd>
              <dt>Source</dt><dd>{escape(c.get('source') or source.get('name') or 'Not specified')}</dd>
            </dl>
          </details>
        </article>""")

    rows = []
    for r in relationships:
        from_domain = domain_for(r.get("from"))
        to_domain = domain_for(r.get("to"))
        rows.append(
            "<tr>"
            f"<td><span class='concept-pill domain-{slug(from_domain)}'>{escape(concept_name(r.get('from')))}</span></td>"
            f"<td><strong>{escape(r.get('relationship') or '')}</strong></td>"
            f"<td><span class='concept-pill domain-{slug(to_domain)}'>{escape(concept_name(r.get('to')))}</span></td>"
            f"<td><span class='subtle-pill'>{escape(r.get('kind') or '')}</span></td>"
            f"<td><span class='subtle-pill'>{escape(r.get('status') or '')}</span></td>"
            f"<td>{render_inline(r.get('notes') or '')}</td>"
            "</tr>"
        )

    questions = "\n".join(f"<li>{escape(q)}</li>" for q in data.get("openQuestions") or []) or "<li>None listed.</li>"

    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
  mermaid.initialize({{
    startOnLoad: true,
    securityLevel: 'strict',
    theme: 'base',
    flowchart: {{ curve: 'basis', htmlLabels: true }}
  }});
</script>
<style>
:root {{
  --bg: #f7f4ed;
  --paper: #fffdf8;
  --panel: #ffffff;
  --ink: #172033;
  --muted: #6b7280;
  --faint: #8a92a3;
  --line: #ded8cc;
  --soft: #f1eee7;
  --shadow: 0 18px 50px rgba(23,32,51,0.08);
}}
{palette_css}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font: 15px/1.5 ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: radial-gradient(circle at top left, #fff8df 0, transparent 34rem), var(--bg); color: var(--ink); }}
main {{ max-width: 1180px; margin: 0 auto; padding: 34px; }}
.kicker {{ color: #8a5a10; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; font-size: 12px; }}
h1 {{ font-size: clamp(30px, 5vw, 54px); line-height: .96; letter-spacing: -0.055em; margin: 8px 0 12px; max-width: 900px; }}
.answer {{ font-size: 18px; max-width: 820px; color: #374151; margin: 0; }}
.orientation {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 22px 0 24px; }}
.orientation div {{ background: rgba(255,255,255,.74); border: 1px solid var(--line); border-radius: 16px; padding: 12px; }}
.orientation strong {{ display:block; margin-bottom: 4px; }}
.map-shell {{ background: var(--panel); border: 1px solid var(--line); border-radius: 24px; box-shadow: var(--shadow); overflow: hidden; }}
.map-head {{ display:flex; align-items:flex-end; justify-content:space-between; gap:16px; padding: 18px 20px 8px; }}
.map-head h2 {{ margin:0; font-size: 20px; }}
.legend {{ display:flex; align-items:center; gap: 10px; flex-wrap: wrap; font-size: 13px; color: #4b5563; }}
.legend ul {{ padding: 0; margin: 0; list-style: none; display: flex; gap: 8px; flex-wrap: wrap; }}
.legend li {{ display: inline-flex; gap: 6px; align-items: center; padding: 4px 8px; background: #fafafa; border: 1px solid var(--line); border-radius: 999px; }}
.swatch {{ width: 11px; height: 11px; display: inline-block; border-radius: 999px; }}
.mermaid-wrap {{ padding: 8px 14px 18px; overflow: auto; }}
.mermaid {{ min-height: 280px; background: #fffefa; border: 1px solid #eee7d8; border-radius: 18px; padding: 14px; }}
.mermaid .cluster-label, .mermaid .cluster-label span {{ font-size: 11px !important; color: #475569 !important; font-weight: 700 !important; }}
.mermaid .edgeLabel, .mermaid .edgeLabel span {{ color: #334155 !important; background: #fffdf8 !important; }}
.mermaid .edgeLabel rect {{ fill: #fffdf8 !important; }}
.mermaid .flowchart-link {{ stroke: #94a3b8 !important; }}
.map-question {{ max-width: 760px; margin: 0 auto 18px; padding: 0 20px; text-align: center; color: #374151; font-size: 17px; }}
.section-title {{ display:flex; align-items:baseline; justify-content:space-between; gap: 16px; margin: 28px 0 12px; }}
.section-title h2 {{ margin:0; font-size: 24px; letter-spacing: -.02em; }}
.hint {{ color: var(--muted); font-size: 13px; }}
.cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(285px, 1fr)); gap: 14px; }}
.card {{ --domain: #64748b; --domain-soft: #f8fafc; --domain-mid: #e2e8f0; position: relative; background: linear-gradient(135deg, var(--domain-soft) 0%, #fffefa 46%, #ffffff 100%); border: 2px solid var(--domain-mid); border-radius: 22px; padding: 16px; box-shadow: 0 10px 28px rgba(23,32,51,0.055); overflow:hidden; }}
.card-accent {{ position:absolute; inset:0 auto 0 0; width: 8px; background: var(--domain); }}
.card::before {{ content:""; position:absolute; inset:0 0 auto 0; height: 76px; background: linear-gradient(90deg, var(--domain-mid), transparent 72%); opacity:.45; pointer-events:none; }}
.card > *:not(.card-accent) {{ position: relative; }}
.card-head {{ display:flex; align-items:flex-start; gap:8px; margin-left: 3px; }}
.domain-label {{ color: var(--domain); background: var(--domain-soft); border: 1px solid var(--domain-mid); border-radius: 999px; padding: 3px 9px; font-weight: 850; margin-right:auto; }}
.card h3 {{ margin: 14px 0 5px; font-size: 25px; letter-spacing: -.025em; color: var(--domain); }}
.hero-card {{ grid-column: span 2; }}
.hero-card h3 {{ font-size: 32px; }}
@media (max-width: 760px) {{ .hero-card {{ grid-column: auto; }} }}
.definition {{ margin: 0; color: #273244; font-size: 15px; }}
.concept-ref {{ --domain:#64748b; --domain-soft:#f8fafc; --domain-mid:#e2e8f0; display:inline; color: var(--domain); background: var(--domain-soft); border: 1px solid var(--domain-mid); border-radius: 7px; padding: 0 4px; font-weight: 750; white-space: nowrap; }}
.connected {{ margin-top: 13px; padding-top: 12px; border-top: 1px solid rgba(23,32,51,.09); }}
.connected h4 {{ margin:0 0 7px; color: var(--muted); font-size: 12px; text-transform: uppercase; letter-spacing:.06em; }}
.rel-chips {{ display:flex; gap: 6px; flex-wrap: wrap; }}
.rel-chip, .concept-pill {{ --domain:#64748b; --domain-soft:#f8fafc; --domain-mid:#e2e8f0; display:inline-flex; align-items:center; border: 1px solid var(--domain-mid); background: var(--domain-soft); color: #1f2937; border-radius: 999px; padding: 4px 8px; font-size: 12px; }}
.concept-pill {{ font-weight: 800; border-left: 4px solid var(--domain); }}
.subtle-pill {{ display:inline-flex; border:1px solid var(--line); background:#fafafa; color:#5b6472; border-radius:999px; padding:3px 7px; font-size:12px; }}
.open {{ margin-top: 10px; background:#fff7ed; border:1px solid #fed7aa; border-radius: 12px; padding: 8px; color:#7c2d12; font-size: 13px; }}
.card-meta {{ margin-top: 12px; color: var(--muted); font-size: 13px; border-top: 1px solid rgba(23,32,51,.08); padding-top: 10px; }}
.card-meta summary {{ cursor:pointer; }}
dl {{ display: grid; grid-template-columns: 70px 1fr; gap: 4px 8px; margin: 9px 0 0; }}
dt {{ color: var(--faint); }} dd {{ margin: 0; }}
.panel {{ background: var(--panel); border: 1px solid var(--line); border-radius: 22px; padding: 16px; box-shadow: 0 10px 28px rgba(23,32,51,0.045); }}
table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
th, td {{ text-align: left; border-bottom: 1px solid var(--line); padding: 10px 8px; vertical-align: top; }}
th {{ color: #596274; font-size:12px; text-transform:uppercase; letter-spacing:.06em; background: #faf8f2; }}
.glossary-panel summary {{ cursor:pointer; font-weight: 850; font-size: 18px; }}
.glossary-table {{ margin-top: 10px; font-size: 13px; }}
.glossary-table th {{ width: 110px; }}
.meta-block {{ margin-top: 20px; color: var(--muted); font-size: 13px; }}
.meta-block summary {{ cursor:pointer; }}
.muted {{ color: var(--muted); }}
@media (max-width: 820px) {{ main {{ padding: 18px; }} .orientation {{ grid-template-columns: 1fr; }} .map-head {{ align-items:flex-start; flex-direction:column; }} }}
</style>
</head>
<body>
<main>
  <header>
    <div class="kicker">Ontology visual map · beta</div>
    <h1>{escape(title)}</h1>
    <div class="orientation" aria-label="Page contents">
      <div><strong>Concepts</strong><span>The important product ideas and what each one means.</span></div>
      <div><strong>Map</strong><span>The visible structure between the main concepts.</span></div>
      <div><strong>Relationship index</strong><span>The traceable relationship list generated from the source.</span></div>
    </div>
  </header>

  <section>
    <div class="section-title"><h2>Concepts</h2></div>
    <div class="cards">{''.join(concept_cards)}</div>
  </section>

  <section class="map-shell" style="margin-top:24px">
    <div class="map-head">
      <div><h2>Map</h2></div>
    </div>
    <div class="mermaid-wrap"><pre class="mermaid">{escape(mermaid)}</pre></div>
    <p class="map-question">{escape(purpose)}</p>
  </section>

  <section class="panel" style="margin-top:24px">
    <div class="section-title" style="margin-top:0"><h2>Relationship index</h2></div>
    <table>
      <thead><tr><th>From</th><th>Relationship</th><th>To</th><th>Kind</th><th>Status</th><th>Notes</th></tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table>
  </section>

  <section class="panel" style="margin-top:18px">
    <h2 style="margin-top:0">Open questions</h2>
    <ul>{questions}</ul>
  </section>

  <details class="panel glossary-panel" style="margin-top:18px">
    <summary>Glossary</summary>
    <table class="glossary-table">
      <tbody>
        <tr><th>Domain</th><td>The product area a concept belongs to. Domain color is applied to concepts wherever they appear.</td></tr>
        <tr><th>Status</th><td>Whether the concept or relationship is observed, inferred, proposed, approved, deprecated, or rejected.</td></tr>
        <tr><th>Kind</th><td>The relationship family, such as structural, dependency, constraint, computed, or inferred.</td></tr>
        <tr><th>AI</th><td>The highest AI capability currently suggested by the source: explain, diagnose, suggest, draft, act, or audit.</td></tr>
        <tr><th>Owner</th><td>The person or team expected to maintain or approve the concept.</td></tr>
        <tr><th>Source</th><td>Where the concept came from. Change the source material, then regenerate this visualizer.</td></tr>
      </tbody>
    </table>
  </details>

  <details class="meta-block">
    <summary>Source and generation details</summary>
    <p><strong>Audience:</strong> {escape(audience)}<br>
    <strong>Source:</strong> {escape(source.get('name') or 'Not specified')}<br>
    <strong>Path:</strong> {escape(source.get('path') or str(source_path))}<br>
    <strong>Source status:</strong> {escape(source.get('status') or 'Not specified')}<br>
    <strong>Generated:</strong> {escape(generated_at)}</p>
    <p>This is a beta generated view. The HTML is not the source of truth.</p>
  </details>
</main>
</body>
</html>
'''


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("Usage: render_ontology_visualizer.py source.json output.html", file=sys.stderr)
        return 2
    source_path = Path(argv[1])
    output_path = Path(argv[2])
    try:
        data = load_source(source_path)
        palette = palette_for(data)
        mermaid = build_mermaid(data, palette)
        html = build_html(data, source_path, palette, mermaid)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
    print(f"Rendered {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
