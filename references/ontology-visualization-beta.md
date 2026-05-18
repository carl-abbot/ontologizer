# Ontology visualization beta

Use this beta module to create a human-readable visual overview of a product ontology without making the visualizer the source of truth.

## Core rule

The visualizer is a generated view. The source of truth must live outside the visualizer in the product's ontology source: concept cards, terminology entries, relationship index, governance records, or another approved product knowledge artifact.

Do not hand-maintain ontology facts inside the generated HTML. Regenerate the visualizer from the source when facts change. Temporary duplication inside generated HTML is acceptable only as a rendering artifact.

## Recommended beta stack

Use:

1. A small structured source file or extracted relationship index.
2. Mermaid flowchart for the structural relationship map.
3. HTML/CSS cards for concept readability.
4. A relationship table below the visual map for traceability.

Mermaid shows structure. HTML shows meaning. The source relationship index remains authoritative.

## Reliable Mermaid controls

Base the visual system on controls that are broadly reliable in Mermaid flowcharts:

- `flowchart LR` or `flowchart TD` for layout direction.
- `subgraph` for domain grouping.
- Node labels for concept names.
- Edge labels for relationship names.
- Basic labelled arrows: `-->|relationship|` for directional relationships. Keep relationship kind/status in labels, cards, and the index rather than relying on edge styling.
- `classDef` for reusable node colors and text/stroke styles.
- `class nodeId className` to assign concept nodes to visual classes.
- `theme: base` and `themeVariables` for predictable rendering.

Treat these as reliable enough for beta use.

## Mermaid controls to avoid in beta

Avoid relying on advanced or renderer-sensitive features unless tested in the target environment:

- Precise node positioning.
- Heavy edge styling or per-edge colors.
- Complex custom shapes as the primary carrier of meaning.
- Dense graphs with many crossings.
- Interactivity inside Mermaid.
- More than about 15 nodes in one Mermaid map.

If a visual meaning matters, encode it in text, labels, cards, or the legend first. Styling can reinforce meaning but should not be the only carrier.

## Visual language v0

Use the same palette in Mermaid and the HTML concept catalog.

Recommended meanings:

- Color: product domain or product area.
- Mermaid subgraph: domain grouping.
- Mermaid node: concept.
- Mermaid edge label: relationship.
- Relationship index kind/status: structural, dependency, constraint, computed, inferred, observed, proposed, approved.
- HTML card badge: concept type, status, AI capability, risk, owner, or open question.
- HTML card border/status badge: status and confidence.

Prefer color for domain because Mermaid can reliably apply node classes and HTML can reliably reuse the same CSS variables.

Use relationship labels rather than relying on line style alone.

## Map types

Use one of these beta map types:

### Domain overview map

Use when product owners need the major product areas and dependencies.

- Show domains and only the most important cross-domain concepts.
- Keep relationship labels high level.
- Prefer 5 to 12 nodes.

### Domain concept map

Use when a team needs to understand one product area.

- Show the core concepts, rules, states, and actions in one domain.
- Include key dependencies from adjacent domains only when needed.
- Prefer 8 to 15 nodes.

### AI-readiness map

Use when the product includes AI explanation, diagnosis, suggestion, drafting, action, or audit.

- Show concepts AI depends on.
- Mark missing constraints, permissions, side effects, or recovery paths in cards and the relationship table.
- Do not imply AI can act unless readiness is explicit in the source.

## Required output sections

When producing a visualization artifact, include:

1. Purpose and audience.
2. Source used and source status.
3. Visual legend.
4. Mermaid structural map.
5. HTML concept catalog or generated HTML visualizer.
6. Relationship index.
7. Open questions and decisions.

For generated HTML, the page itself should include the source path/name, generation timestamp if available, legend, Mermaid map, concept catalog, and relationship table.

## Agent workflow

1. Identify or create the ontology source outside the visualizer.
2. Extract only the concepts and relationships needed for the map purpose.
3. Choose a small domain palette and document it in the source or legend.
4. Render Mermaid from the relationship source.
5. Render HTML cards from the same concept source.
6. Include the relationship table for traceability.
7. Mark the output as beta/generated and tell the user to update the source, not the generated visualizer.

## Quality bar

A good beta visualization is:

- Clear before it is beautiful.
- Small enough to read in one sitting.
- Consistent with the source ontology.
- Explicit about uncertainty, status, and open questions.
- Easy to regenerate.
- Useful even if Mermaid styling degrades, because labels and tables preserve meaning.
