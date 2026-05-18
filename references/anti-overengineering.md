# Anti-overengineering guidance

## Rule

Only model what helps someone make a better product, design, implementation, communication, or AI decision.

## Keep it light when

- The term is local to one screen or document.
- It is unlikely to be reused.
- It has no meaningful relationships, states, rules, or actions.
- It does not affect AI behavior.
- A glossary entry resolves the confusion.

## Go deeper when

- The concept is reused across teams, surfaces, data, or docs.
- Ambiguity is causing repeated confusion.
- The concept has important relationships, states, lifecycle, rules, or permissions.
- A feature depends on it.
- AI will reason about or act on it.
- Mistakes would create product, legal, financial, trust, or user-safety risk.

## Warning signs

- Every term gets a full concept card.
- The ontology creates more meetings than decisions.
- The ontology is maintained but ignored.
- The model mirrors the org chart instead of the product world.
- The agent produces giant diagrams nobody uses.
- AI uses the ontology to sound precise but cannot act more safely.
- Nothing can be deleted.

## Pruning moves

- Merge duplicates.
- Deprecate stale terms.
- Downgrade concept cards to glossary entries.
- Mark speculative concepts as proposed or rejected.
- Archive decisions that no longer apply.
- Remove fields from templates that nobody uses.

## Necessary test

Before adding ontology structure, ask:

1. What decision does this support?
2. Who will use it?
3. What product surface or AI behavior does it affect?
4. What confusion does it reduce?
5. Who will maintain it?

If these answers are weak, do less.
