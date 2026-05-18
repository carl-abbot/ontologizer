# Ontology principles for product work

## Working definition

A product ontology is a structured model of product meaning. It defines the product's important concepts, relationships, states, rules, actions, terms, and sources so humans and AI can reason about the product more consistently.

## What ontology is not

| Thing | Difference from ontology |
|---|---|
| Glossary | Defines terms, but usually does not model relationships, rules, states, or actions. |
| Taxonomy | Organizes categories, usually as a hierarchy. Ontology also models many relationship types and constraints. |
| Information architecture | Organizes surfaces and content for user navigation. Ontology defines the meaning beneath those surfaces. |
| Data schema | Defines storage shape. Ontology defines meaning. |
| Domain model | Often overlaps with ontology, but may be more implementation-focused. |
| Knowledge graph | A graph of facts that often uses an ontology as its schema layer. |

## Core product payoff

A good product ontology helps teams answer:

- What is this thing?
- Is this the same as that?
- Where does this concept belong?
- What can happen to it?
- What is allowed or impossible?
- What depends on it?
- What should the user call it?
- Can AI safely reason about or act on it?

## Product quality principle

The interface can hide complexity, but the product cannot be confused about the complexity. A simple UI needs a coherent underlying model, not a simplistic one.

## Ontology quality standard

A product ontology should be:

- Clear: understandable definitions.
- Distinct: concepts do not overlap accidentally.
- Useful: each element supports real decisions or behavior.
- Stable: core concepts do not change meaning casually.
- Composable: new features can connect to it.
- User-aware: reflects user language and mental models.
- System-aware: respects implementation constraints.
- AI-ready: supports safe explanation, diagnosis, suggestion, drafting, action, and audit when needed.
- Maintainable: versioned, governed, and pruned.
