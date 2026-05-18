# Feature ontology review: Multi-currency billing

## Feature

Allow customers to be billed in multiple currencies.

## Concepts identified

| Concept | Type | Existing / new / uncertain | Notes |
|---|---|---|---|
| Customer | Object | Existing | Buyer or account being billed. |
| Subscription plan | Object | Existing | May currently assume one price. |
| Price | Object or property | Existing, needs review | Should likely become a concept if currency, effective date, and market vary. |
| Currency | Context or object | New | Needed for amount interpretation. |
| Exchange rate | Object/event/rule | New | May need provenance and effective date. |

## Key modeling issue

If price is currently a simple property, multi-currency billing may require reifying price into a concept with amount, currency, effective date, source, and applicable context.

## Risks

- Showing historical invoices with current exchange rates.
- Treating currency as display-only when it affects billing, tax, refunds, and reporting.
- Allowing AI to “change price” without specifying currency and effective date.

## Recommendation

Model SubscriptionPrice as a concept if prices vary by currency, market, or effective date. Create an ontology decision record before implementation.
