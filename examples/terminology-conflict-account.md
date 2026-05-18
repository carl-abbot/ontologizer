# Terminology conflict: Account

## Situation

The product uses “Account” in two different ways:

| Context | Meaning |
|---|---|
| CRM and sales | Customer company or organization. |
| Billing | Payment account or billing profile. |

## Issue

The same label makes the settings UI ambiguous. A user who opens “Account settings” may not know whether they are editing company identity, login credentials, or payment information.

## Recommendation

Split the terms:

| Preferred term | Meaning |
|---|---|
| Customer account | The customer organization or business relationship. |
| Billing profile | Payment details, invoices, tax information, and billing contact. |

## Decision needed

Approve preferred terms and identify surfaces that need migration: settings navigation, docs, support macros, analytics names, and AI prompts.
