# Concept types

Use these types to classify product meaning. Treat them as a practical vocabulary, not a rigid taxonomy.

| Type | Plain definition | Product example | Interface implication | AI implication | Common mistake |
|---|---|---|---|---|---|
| Object | A thing with identity. | Product, Customer, Order, Workspace. | Usually appears as a noun, record, card, detail page, or list item. | AI can retrieve, compare, update, or link instances if permitted. | Modeling roles, states, or relationships as objects. |
| Property | An attribute or literal value of a thing. | Product title, price, weight, email. | Appears as a field, label, column, or filter. | AI can read, validate, transform, or draft values. | Treating relationships as text fields. |
| Relationship | A connection between things. | Product has Variants; Order belongs to Customer. | Appears through links, assignments, ownership, membership, navigation, or joined views. | AI must understand dependencies and side effects. | Hiding important relationships as static properties. |
| State | A condition or lifecycle stage. | Draft, Active, Archived, Fulfilled, Cancelled. | Appears as badges, disabled/enabled actions, empty states, or progress. | AI must know valid transitions and blockers. | Allowing contradictory states or undefined transitions. |
| Event | Something that happened at a time. | Order placed, payment failed, product published. | Appears in logs, timelines, activity feeds, audit trails. | AI can diagnose from event history and explain sequence. | Storing events as vague properties without history. |
| Rule | A condition, constraint, or policy. | Discount expires after end date; only admins can refund. | Appears as validation, disabled actions, warnings, eligibility logic. | AI must check rules before suggesting or acting. | Treating rules as copy instead of behavior. |
| Action | Something a user or system can do. | Publish product, refund order, invite member. | Appears as buttons, commands, menus, automations. | AI needs preconditions, permissions, effects, side effects, and rollback. | Using vague actions like “manage” or “update.” |
| Role | Actor category with permissions or responsibilities. | Admin, Owner, Support agent, Buyer. | Shapes visibility, access, and task flows. | AI must respect authorization and user intent. | Confusing role with state, persona, or account type. |
| Context | Scope where meaning or rules change. | Market, region, workspace, plan, device, time period. | Controls which terms, rules, settings, or surfaces apply. | AI must apply the right ontology slice. | Assuming a term has one global meaning. |
| Source/provenance | Where a fact, value, or definition came from. | User research, API docs, policy, vendor feed, AI inference. | Appears in citations, audit trails, confidence indicators. | AI uses provenance to explain, trust, and resolve conflicts. | Treating stale or inferred material as approved truth. |

## Classification shortcut

When a concept is confusing, ask:

1. Is it a thing, property, relationship, state, event, rule, action, role, context, or source?
2. Can there be one or many?
3. Does it change over time?
4. Who or what creates it?
5. What actions are valid?
6. What depends on it?
7. What term would users use?
8. What must AI know to explain or act on it?
