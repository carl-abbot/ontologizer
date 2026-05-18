# Concept card: Variant

## Name

Variant

## Status

Proposed

## Working definition

A specific purchasable version of a Product that differs by attributes such as size, color, material, or other options.

## Concept type

Object

## User-facing terms

- Variant
- Option combination
- Size/color version

## Internal terms

- SKU
- Product variant

## Examples

- Blue wool sweater, size M.
- Red T-shirt, size L.

## Related concepts

| Relationship | Concept | Notes |
|---|---|---|
| belongs to | Product | A variant is managed under a parent product. |
| has | Inventory item | Inventory is often tracked at variant level. |
| may have | Price | Prices may vary by variant or market. |

## Properties

- SKU
- Option values
- Barcode
- Weight

## States

- Active
- Unavailable
- Archived

## Valid actions

- Create
- Edit
- Duplicate
- Archive
- Adjust inventory

## Rules and constraints

- A variant must belong to one product.
- A product may have one or many variants depending on the product model.

## Interface implications

Product-level settings should not be shown as if they apply to each variant when they do not. Variant-level inventory, pricing, and option values should be visually distinguishable.

## AI implications

AI can explain variants if Product and Variant are defined. AI should not update availability or inventory without understanding market, inventory, publishing, and permission rules.

## Open questions

- Can variants exist without inventory tracking?
- Can price be set independently per variant in every market?
