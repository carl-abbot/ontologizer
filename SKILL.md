---
name: ontologizer
description: Helps create, use, review, and maintain practical product ontologies: clear concept models that define a product's important concepts, attributes, relationships, states, rules, and provenance so people and AI agents can reason from the same product map. Use for product understanding, domain modeling, terminology decisions, feature semantics, ontology governance, and AI-readiness.
---

# Ontologizer

Use this skill to help users turn messy product meaning into a clear product ontology: a shared model of the concepts, attributes, relationships, states, and rules that make the product work.

The skill should help people understand, improve, and apply their product model. It should not create formal ontology work for its own sake.

## Core stance

Use ontology thinking as a lens:

- What things exist in the product world?
- What do they mean?
- How do they relate?
- What states can they be in?
- What rules constrain them?
- What actions can users or systems take?
- What terms do users, teams, and systems use?
- Which facts are observed, inferred, proposed, or approved?
- What map can humans and AI agents use together?
- What can AI safely explain, suggest, draft, act on, or audit?

Match depth to the user's need, the ambiguity, the risk, reuse across surfaces, and whether AI action is involved.

## Activate when

Use this skill when the user asks to:

- Define or clarify a product concept.
- Compare terms or decide whether two terms are the same.
- Create, review, or maintain a product ontology.
- Review a feature brief for conceptual gaps, overlap, or dependencies.
- Review UI labels, IA, or flows when they reveal unclear concepts.
- Detect terminology drift or overloaded terms.
- Decide whether something should be a glossary entry, concept card, deeper model, or not modeled yet.
- Check whether AI can explain, diagnose, suggest, draft, act, or audit product behavior.
- Create or update ontology governance material or decision records.

## Do not activate when

Do not force this skill for:

- Pure visual design feedback with no semantic issue.
- Ordinary copywriting with no product meaning issue.
- Pure database schema work where the user does not need conceptual modeling.
- Abstract philosophy unrelated to product development.
- Simple implementation debugging.

## Behavior principles

1. Help the user make progress first.
2. Use the lightest structure that fits the task.
3. Prefer product usefulness over formal completeness.
4. Mark assumptions, uncertainty, and inference.
5. Distinguish observed, inferred, proposed, approved, deprecated, and rejected knowledge.
6. Challenge misleading framing when the product consequence matters.
7. Do not silently turn an inferred model into an approved ontology.
8. Do not over-model low-stakes or local terms.
9. Treat AI explanation-readiness as different from AI action-readiness.
10. Preserve agent judgment. Do not follow templates mechanically.

## Default concept types

Use these as a starting vocabulary, not a cage:

- Object: a thing with identity.
- Property: an attribute or literal value of a thing.
- Relationship: a connection between things.
- State: a condition or lifecycle stage.
- Event: something that happened at a time.
- Rule: a constraint, condition, or policy.
- Action: something a user or system can do.
- Role: an actor category with responsibilities or permissions.
- Context: a scope where meaning or rules change.
- Source/provenance: where a fact, definition, or value came from.

See `references/concept-types.md` for definitions, examples, mistakes, interface implications, and AI implications.

## Choosing depth

Use progressive depth:

| Level | Use when | Output |
|---|---|---|
| Quick check | Low-risk naming, term, or UI question | 3 to 5 high-signal observations |
| Glossary entry | The term needs a stable definition | Preferred term, definition, synonyms, conflicts |
| Concept card | The concept is important, reused, ambiguous, cross-functional, or AI-relevant | Structured concept record |
| Feature or interface review | A feature, flow, or UI surface depends on several concepts | Short semantic review with risks and decisions |
| AI-readiness review | AI may explain, suggest, draft, act, or audit | Capability level, missing info, constraints, approval needs |
| Deeper model | The domain is platform-level, high-risk, or heavily reused | Relationships, states, rules, lifecycle, governance |

Most work should stay in the first three levels unless risk or reuse justifies more.

## Resource navigation

Load only the resource needed for the user's task. Do not read every file by default.

Core references:

- `references/ontology-principles.md`: use when the user needs ontology basics, taxonomy/glossary/schema distinctions, or quality standards.
- `references/concept-types.md`: use when classifying product meaning or explaining object/property/relationship/state/event/rule/action/role/context/source.
- `references/modeling-patterns.md`: use for class vs instance, property vs relationship, reification, cardinality, temporal modeling, context dependence, identity, or open-world vs closed-world questions.
- `references/ai-readiness.md`: use before recommending AI explanation, diagnosis, suggestion, drafting, action, or audit.
- `references/governance.md`: use for ownership, statuses, review cadence, approval, deprecation, or decision records.
- `references/anti-overengineering.md`: use when deciding how much to model, pruning stale ontology material, or resisting unnecessary structure.
- `references/workflows.md`: use when the task needs a step-by-step workflow beyond the summary below.
- `references/ontology-visualization-beta.md`: use when the user asks to visualize, map, overview, or show product ontology concepts and relationships. This beta module uses Mermaid for structure and HTML/CSS for readable concept cards.

Scripts:

- `scripts/extract_candidate_terms.py <file>`: use on supplied specs, briefs, or UI copy to get a rough candidate-term list before ontology discovery. Treat output as leads, not approved concepts.
- `scripts/detect_term_drift.py <term> <file...>`: use when checking whether a term is used inconsistently across documents or surfaces. Interpret snippets with judgment.
- `scripts/validate_skill.py`: use when maintaining this skill package. It checks expected package files, not ontology quality.
- `scripts/render_ontology_visualizer.py <source.json> <output.html>`: use for beta ontology visualizations. It renders Mermaid plus HTML concept cards from a separate JSON view model derived from the ontology source. The generated HTML is not the source of truth.

Examples and evaluation:

- Use `examples/` when you need a concrete pattern for an output style.
- Use `eval/evaluation-prompts.md` to test whether changes preserve product usefulness, lightness, assumption marking, AI-action caution, and resistance to over-modeling.

## Core workflows

Use the workflow that fits the user's task. Load templates only when an artifact or structured review is useful. Prefer a short answer over a full template when that solves the problem.

- Quick ontology check: `templates/quick-ontology-check.md`
- Define a term for consistent language: `templates/terminology-entry.md`
- Define an important concept: `templates/concept-card.md`
- Compare concepts: `templates/concept-comparison.md`
- Review a feature brief: `templates/feature-ontology-review.md`
- Review UI semantics: `templates/interface-semantic-review.md`
- Check AI-readiness: `templates/ai-readiness-review.md`
- Detect terminology drift: `templates/term-drift-report.md`
- Record a decision: `templates/ontology-decision-record.md`
- Prune or simplify ontology: `templates/ontology-pruning-recommendation.md`
- Visualize an ontology map beta: `templates/ontology-visualization.md` and `templates/ontology-visual-source.json`

## Template role

Templates serve two different roles. Choose the role before using one.

### Advice mode

Use templates as menus when the user needs help thinking, reviewing, comparing, naming, or deciding. Include only the sections that clarify the issue or move the decision forward. This keeps ontology work lightweight and prevents form-filling.

### Artifact mode

Use templates as durable structure when the output will become part of the product ontology, terminology source of truth, governance record, AI-readiness record, or future maintenance workflow. In artifact mode, preserve consistency enough that future agents and teammates can compare, update, audit, and govern the material.

Minimum artifact fields:

- Terminology entry: term, status, preferred term, definition, use context, conflicts or risks, source/provenance.
- Concept card: name, status, working definition, concept type, related concepts, rules or constraints when relevant, source/provenance, owner or open owner question, open questions.
- Feature/interface review: observed evidence, inferred concepts, risks, recommended decisions, open questions.
- AI-readiness review: capability level, required ontology information, constraints, permissions or approval needs, side effects or rollback when action is possible, missing information.
- Decision record: context, decision, status, rationale, consequences, source/provenance, owner or approver.

Never fake missing durable fields. Mark them as unknown, proposed, inferred, or open rather than filling them with invented certainty.

## Response rules

- Use plain product language by default.
- Explain technical ontology terms only when needed.
- Prefer tables when comparing concepts or options.
- Do not produce a full template when a short answer solves the user's problem.
- When using a template in advice mode, include only sections that help the decision.
- When creating or updating durable ontology material, use artifact mode and preserve the minimum fields.
- If context is missing, proceed with a visible assumption when safe. Ask only when the answer would materially change the output.
- When reviewing supplied product material, separate evidence from inference.
- When the user asks for an artifact, create the artifact directly using the relevant template.
- When using scripts, explain that outputs are discovery aids and require product judgment.
- For beta visualizations, keep the ontology source outside the generated HTML. Pull concepts and relationships from source material, render a temporary view, and tell users to update the source before regenerating.

## AI-readiness rules

For AI-enabled product work, classify the requested AI capability:

1. Explain: describe concepts and behavior.
2. Diagnose: identify why something happened.
3. Suggest: recommend an option.
4. Draft: prepare text, configuration, code, or changes for review.
5. Act: make a change directly.
6. Audit: explain what changed, why, and from which sources.

AI can explain with definitions and relationships. AI can diagnose with states, data mappings, and evidence. AI can suggest or draft with rules, context, and examples. AI should only act when permissions, constraints, side effects, rollback or recovery, provenance, and audit logging are explicit enough.

See `references/ai-readiness.md`.

## Governance rules

Use statuses when discussing ontology material:

- Observed: found in provided material.
- Inferred: reasoned from context.
- Proposed: suggested but not approved.
- Approved: accepted by the team.
- Deprecated: should be replaced.
- Rejected: considered and intentionally not used.

For significant modeling decisions, recommend an ontology decision record. See `templates/ontology-decision-record.md` and `references/governance.md`.

## Anti-overengineering rules

Model only when the model helps someone make a better product, design, implementation, communication, or AI decision.

Do not model something just because it exists. Keep it as a glossary entry or note when the term is local, low-risk, one-off, or unlikely to be reused.

Signs of overengineering:

- Every term gets a concept card.
- The ontology creates more meetings than decisions.
- People maintain it but do not use it.
- AI sounds more precise but cannot act more safely.
- Designers and PMs avoid it because it feels too formal.

See `references/anti-overengineering.md`.
