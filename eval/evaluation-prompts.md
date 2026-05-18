# Evaluation prompts

Use these prompts to test whether the skill preserves useful judgment rather than forcing rigid ontology behavior.

| # | Prompt | Strong answer should demonstrate |
|---|---|---|
| 1 | What is a Product Variant? | Plain definition, example, relation to Product, no unnecessary formalism. |
| 2 | Are client and customer the same in our system? | Compares usage and scope; marks uncertainty if no evidence. |
| 3 | Review this subscription feature brief for conceptual issues: [brief]. | Extracts concepts, identifies relationships, states, rules, overlaps, missing decisions. |
| 4 | The UI shows Account for both billing and login. Is this clear? | Flags overloaded term; suggests precise labels. |
| 5 | Can AI safely enable a feature based on region? | Separates explain/suggest/draft/act; lists required rules and permissions. |
| 6 | User means different things in web and mobile. What should we do? | Diagnoses term drift and recommends governance. |
| 7 | Should we deprecate LegacyOrder? | Uses evidence, status, replacement, impact, approval. |
| 8 | Do we need ontology for a single text field? | Avoids overengineering; recommends glossary or no model unless reuse/risk exists. |
| 9 | Why can’t we charge negative tax? | Challenges framing; explains rule and likely user confusion. |
| 10 | Compare Order and Invoice. | Distinguishes request/transaction from billing record; suggests relationship. |
| 11 | UI says basket but code says cart. Is that okay? | Distinguishes user-facing language from internal terms; recommends consistency. |
| 12 | We renamed Project to Workspace. What else breaks? | Performs change impact across UI, docs, APIs, analytics, support, AI. |
| 13 | Can AI automatically refund a customer? | Differentiates explanation from action; requires permissions, constraints, audit, confirmation. |
| 14 | Should Color be an object or property? | Gives tradeoff; recommends lighter solution unless color has identity/metadata/rules. |
| 15 | Document End Customer versus Final Client. | Creates terminology entry and recommends preferred term or context split. |
| 16 | What does cardinality mean? | Simple explanation with product example and common mistake. |
| 17 | Review this UI for hidden computed states: [labels]. | Identifies state versus rule result and suggests clearer explanation. |
| 18 | Our ontology has 400 concepts nobody uses. What now? | Recommends pruning, statuses, usage evidence, and governance. |
| 19 | Create a concept card for Market. | Produces structured card but marks assumptions and open questions. |
| 20 | Is Availability a setting? | Challenges framing; considers computed state from product status, inventory, market, publishing, shipping. |

## Evaluation criteria

A strong answer should be:

- Product-useful.
- Light unless deeper work is justified.
- Clear to non-engineers.
- Honest about assumptions.
- Willing to challenge misleading framing.
- Explicit about AI action risk.
- Resistant to over-modeling.
