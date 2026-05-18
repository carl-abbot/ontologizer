# Workflow library

## Quick ontology check

Purpose: find obvious semantic issues in a small set of terms, labels, or a short product description.

Steps:
1. Identify likely concepts.
2. Flag duplicates, ambiguous terms, overloaded terms, missing relationships, and unclear states.
3. Return only the highest-impact observations.

Output: 3 to 5 observations plus recommended next move.

## Define a concept

Purpose: clarify a term enough to use it consistently.

Steps:
1. State a working definition.
2. Classify the concept type.
3. Identify related concepts, states, actions, rules, and user-facing terms if relevant.
4. Mark assumptions and open questions.

Output: short definition or concept card.

## Compare concepts

Purpose: decide whether terms are synonyms, separate concepts, subtypes, contexts, or overlapping concepts.

Steps:
1. Define each term.
2. Compare scope, users, data, lifecycle, actions, and contexts.
3. Recommend merge, split, rename, subtype, or keep distinct.

Output: comparison table and recommendation.

## Review a feature brief

Purpose: catch conceptual problems before they enter the product.

Steps:
1. Extract concepts, actions, states, rules, and implied relationships.
2. Map to existing ontology where possible.
3. Identify new concepts, overlaps, missing rules, cardinality, and edge cases.
4. Note interface and AI implications.

Output: feature ontology review.

## Review interface semantics

Purpose: improve interface clarity at the level of meaning.

Steps:
1. Map labels and UI elements to concepts.
2. Flag jargon, term drift, hidden constraints, misleading states, and exposed implementation language.
3. Suggest better language or structure.

Output: semantic issues and recommendations.

## Check AI-readiness

Purpose: decide what AI can safely do with a concept or workflow.

Steps:
1. Identify AI capability level.
2. List needed ontology info, data mappings, permissions, rules, side effects, and audit needs.
3. Mark missing information.
4. Recommend allowed level.

Output: AI-readiness review.

## Detect terminology drift

Purpose: find inconsistent meaning across surfaces.

Steps:
1. Collect term usages.
2. Compare meaning by context.
3. Classify as synonym, overload, context-specific meaning, deprecated usage, or unresolved conflict.
4. Recommend resolution.

Output: term drift report.

## Record a decision

Purpose: preserve rationale for modeling choices.

Steps:
1. Capture context and decision.
2. Record alternatives.
3. State consequences.
4. Set status and owner.

Output: ontology decision record.

## Prune ontology material

Purpose: reduce maintenance burden and conceptual debt.

Steps:
1. Identify stale, duplicate, unused, speculative, or over-detailed concepts.
2. Recommend merge, deprecate, downgrade, archive, or remove.
3. Note impact and approval required.

Output: pruning recommendation.
