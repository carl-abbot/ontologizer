# AI-readiness review: Make product available in Germany

## Scenario

User asks: “Make this product available in Germany.”

## Requested AI capability

Act

## Allowed level

Draft for review unless the product ontology explicitly defines permissions, constraints, side effects, and rollback for every required action.

## Required ontology information

- Product
- Variant
- Germany
- Market
- Catalog inclusion
- Price and currency
- Inventory and sell-without-stock behavior
- Shipping eligibility
- Tax and duties context
- Publishing state
- Permissions
- Audit log requirements

## Missing information likely to block direct action

- Whether Germany belongs to an existing market.
- Whether product availability is directly set or computed.
- Whether required prices and inventory exist.
- Whether the requesting user has permission.
- Whether shipping and tax rules are configured.

## Recommendation

AI may explain the required steps and diagnose blockers. It may draft the proposed configuration changes. It should not act directly until the required permissions, constraints, side effects, and rollback path are explicit.
