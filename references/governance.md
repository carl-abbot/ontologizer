# Governance

A product ontology is a living product artifact. It needs governance light enough to use and strong enough to trust.

## Statuses

| Status | Meaning |
|---|---|
| Observed | Found in product material, UI, docs, data, or research. |
| Inferred | Reasoned from context but not directly stated. |
| Proposed | Suggested for adoption but not approved. |
| Approved | Accepted as part of the ontology. |
| Deprecated | Should be replaced or avoided. |
| Rejected | Considered and intentionally not used. |

## Ownership

For important concepts, define:

- Owner.
- Reviewers.
- Source of truth.
- Affected teams or surfaces.
- Review date or trigger.

## Decision records

Use ontology decision records for significant choices:

- New core concept.
- Rename or deprecation.
- Merge or split.
- Change in cardinality.
- Change in state model.
- Change that affects AI action.
- Change that affects multiple teams or product surfaces.

Use `templates/ontology-decision-record.md`.

## Review cadence

Use lightweight review triggers:

- Before major feature work that introduces new concepts.
- Before enabling AI action.
- When terminology drift appears.
- During major IA or navigation changes.
- Quarterly for core ontology hygiene if the product is actively evolving.

## Source of truth

Prefer a place the team already uses and can review:

- Version-controlled repository.
- Product handbook.
- Design system documentation.
- Internal knowledge base.
- Ontology tool, if the team already has one.

The skill should help create and review material, but it should not become a hidden second source of truth.

## Human approval

Require human approval for:

- Approved status.
- Deprecation or removal.
- Changes to core concepts.
- Changes affecting UI, docs, APIs, analytics, or support.
- AI action-readiness.
