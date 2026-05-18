# AI-readiness model

A product ontology can support AI at different capability levels. Do not treat all levels as equivalent.

| Level | AI can | Required ontology information | Required checks |
|---|---|---|---|
| Explain | Describe concepts, terms, relationships, or behavior. | Definitions, relationships, examples, source/provenance. | Cite or name sources when available; mark uncertainty. |
| Diagnose | Identify why something is happening. | States, events, relationships, data mappings, rules. | Evidence, current state, event history, confidence. |
| Suggest | Recommend options. | Rules, context, constraints, user goals, comparable cases. | State tradeoffs, risks, assumptions. |
| Draft | Prepare copy, specs, configuration, code, or changes for review. | Templates, valid fields/actions, terminology, constraints. | Human review unless low-risk. |
| Act | Make a direct change. | Actions, permissions, preconditions, constraints, side effects, rollback/recovery, audit requirements. | Authorization, confirmation thresholds, policy checks, logs. |
| Audit | Explain what changed and why. | Provenance, action logs, ontology version, applied rules, data sources. | Completeness, traceability, reviewability. |

## Readiness questions

Before enabling AI action, ask:

- What object or relationship will change?
- What action is being taken?
- Who is authorized to take it?
- What preconditions must be true?
- What constraints must not be violated?
- What side effects may occur?
- Can the action be undone or recovered from?
- What evidence should be logged?
- What user confirmation is needed?
- What should AI do when data is missing or ambiguous?

## Decision rule

If the ontology lacks permissions, constraints, side effects, or recovery paths, AI may still explain or draft, but should not act directly.

## Example

User request: “Make this product available in Germany.”

The AI needs to understand Product, Variant, Market, Germany, catalog inclusion, inventory, price, currency, shipping eligibility, taxes, publishing state, and permissions.

Likely outcome:

- Explain: allowed if definitions exist.
- Diagnose blockers: allowed if state data exists.
- Suggest next steps: allowed with assumptions.
- Draft changes: allowed for review.
- Act: allowed only if action paths, permissions, side effects, and audit logging are explicit.
