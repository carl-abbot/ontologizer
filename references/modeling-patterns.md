# Modeling patterns and anti-patterns

## Class versus instance

A class is a type of thing. An instance is one actual thing.

- Class: Product.
- Instance: Blue wool sweater, SKU BWS-001.

Mistake: using the same word for the concept, the record, the page, and the user-facing object without clarifying which is meant.

## Property versus relationship

Use a property for literal values. Use a relationship when the value is another concept with identity or behavior.

- Property: Product has title.
- Relationship: Product belongs to Collection.

Mistake: storing `customerName` as text on Order when Order should link to Customer.

## Reification

Turn a relationship into a concept when the relationship has properties, state, history, permissions, or behavior.

- Simple: User belongs to Team.
- Reified: Membership has role, invite status, start date, inviter, permissions.

Product examples: Order, Subscription, Assignment, Permission grant, Reservation, Listing.

## Cardinality

Model how many things can relate.

- One-to-one: one order has one order number.
- One-to-many: one product has many variants.
- Many-to-many: products can belong to many collections; collections contain many products.

UI impact: cardinality determines whether the UI needs a field, list, assignment flow, table, empty state, or bulk action.

## State versus rule result

A state may be directly set or computed.

Example: Availability might not be a simple setting. It may be computed from product status, market inclusion, inventory, channel publishing, and shipping eligibility.

Mistake: presenting a computed result as a direct toggle without explaining blockers.

## Temporal modeling

Use time explicitly when past, present, scheduled, or effective truth matters.

Examples:

- Price effective from June 1.
- Subscription renews monthly.
- Product was available in Germany last quarter.
- Permission was granted by Ana on March 3.

Mistake: overwriting values when audit, history, analytics, or legal accuracy needs the old value.

## Context dependence

Some terms are valid only within a scope.

Examples:

- Active product.
- Active subscription.
- Active staff account.

Same label, different meaning. Either define context-specific meanings or use more precise labels.

## Open world versus closed world

Closed-world assumption: missing data means false. This is common in product systems.

Open-world assumption: missing data means unknown. This is common in formal ontology.

Product guidance: user interfaces often need operational decisions, but the ontology should not pretend unknown facts are false unless the product has chosen that rule.

## Identity

Ask what makes something the same thing over time.

- A product changes title. Same product?
- A customer changes email. Same customer?
- Two accounts merge. Which identity survives?
- A variant changes SKU. Same variant?

Mistake: using mutable user-facing labels as identity.

## Ontological commitment

Every modeled concept is a commitment about what exists and matters in the product world.

Ask before adding central concepts:

- Will this affect navigation, permissions, analytics, APIs, docs, support, or AI behavior?
- Is the team ready to maintain this distinction?
- What would it cost to reverse?
