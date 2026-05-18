# Ontology decision record: 0003-order-tax-location

## Status

Proposed

## Decision

Model tax calculation at the line-item level, with an order-level tax total derived from line items.

## Context

The product needs to support regional tax rules, discounts, refunds, and partial fulfillment. A single order-level tax amount is simpler but cannot explain taxes when items have different tax treatments.

## Options considered

| Option | Pros | Cons |
|---|---|---|
| Order-level tax | Simple UI and data model. | Poor support for partial refunds, item-specific rules, and audit. |
| Line-item-level tax | More accurate and auditable. | More complex data and UI explanation. |

## Consequences

- Invoices can show tax by item.
- Refund flows can calculate tax more accurately.
- AI can explain tax with item-level evidence.
- UI should still show a simple order-level total by default.

## Review trigger

Before launching international tax support.
