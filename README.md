# Ontologizer

Ontologizer is an OpenClaw agent skill for people who want their product to use the same words everywhere.

It helps you define the main concepts in an app, spot where language has drifted, and give AI agents a clear model of how the product works. The point is not to build a formal ontology for its own sake. The point is to make product, design, support, engineering, and AI work from the same map.

## What it helps with

- Define product concepts in plain language.
- Compare terms that sound similar but mean different things.
- Review UI copy and flows for confusing product language.
- Turn messy feature briefs into cleaner concept maps.
- Decide what an AI can safely explain, suggest, draft, act on, or audit.
- Keep ontology material lightweight enough that people will actually use it.

## Example

In a pet-care booking app, teams may use “visit,” “booking,” “walk,” “drop-in,” and “care session” as if they mean the same thing. They often do not.

Ontologizer helps separate the concepts:

- a booking is the agreement,
- a visit is the scheduled care event,
- a care instruction is what the sitter must follow,
- a pet has needs, risks, and routines,
- an emergency contact has a role when something goes wrong.

Once those concepts are clear, the product can use better labels, the support team can answer consistently, and an AI assistant can speak about the product without inventing its own rules.

## Structure

- `SKILL.md` defines the skill behavior.
- `references/` contains deeper guidance.
- `templates/` contains reusable output shapes.
- `examples/` contains sample outputs.
- `scripts/` contains small helper tools for term extraction, drift checks, and visualization experiments.
