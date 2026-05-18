# Ontology visualization beta artifact

Use this when the user asks to show, visualize, map, or create an overview of important product concepts and relationships.

This artifact is a generated view. Link to the source ontology material and relationship index. Do not treat the visualization as the source of truth.

## Purpose

[What this map helps someone understand or decide]

## Audience

[Product owner / designer / engineer / AI team / support / mixed]

## Source used

- Source: [Concept cards / glossary / relationship index / product spec]
- Source status: [Observed / Inferred / Proposed / Approved]
- Generated from: [path or description]

## Visual legend

- Color: [domain/product area]
- Mermaid subgraph: [domain grouping]
- Node: [concept]
- Edge label: [relationship]
- HTML badges: [type, status, AI-readiness, risk, owner, open question]

## Mermaid structural map

```mermaid
flowchart LR
  %% Keep this small. Prefer 5-15 nodes.
  subgraph Catalog
    product[Product]
    variant[Variant]
  end

  product -->|has| variant

  classDef catalog fill:#dbeafe,stroke:#2563eb,color:#0f172a
  class product,variant catalog
```

## Concept catalog

[Use generated HTML cards or concise Markdown cards. Pull facts from the source ontology material.]

## Relationship index

| From | Relationship | To | Kind | Status | Notes |
|---|---|---|---|---|---|
| [Concept] | [relationship] | [Concept] | [structural/dependency/constraint/computed/inferred] | [status] | [notes] |

## Open questions and decisions

- [Question or decision needed]
