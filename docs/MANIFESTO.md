# Founding manifesto

Status: founding design direction · 0.1

VYBINT is designed as an AI-native, general-purpose programming language and explores a programming model in which intent is not a comment, an
out-of-band prompt or a substitute for engineering. Intent is structured input
whose relationship to source, implementation and evidence can be inspected.

## The problem

Natural-language coding workflows shorten the path from idea to implementation
but often obscure decisions: what the model assumed, what it changed, what it
tested, and which properties remain unverified. Traditional source is excellent
at representing procedures but generally does not encode the complete intention
behind a change.

VYBINT's research question: does putting intent and formal constraints in the same
language make human–AI software construction more understandable and testable?

## Principles

1. **Humans set goals and authority.** No model silently broadens permissions.
2. **Intent is not proof.** Informal requirements cannot be assumed to hold.
3. **The formal core is sufficient on its own.** Offline compilation of programs
   without inference is a target design property.
4. **Inference is explicit.** Model requests yield reviewable candidates.
5. **Builds do not sample models.** Resolved artifacts are part of build inputs.
6. **Diagnostics are evidence.** A claim should identify what was checked and
   how, not collapse syntax, typing, testing and proof into a green badge.
7. **Language design is experimental.** Prefer falsifiable prototypes over hype.

## Distinctive research direction

VYBINT treats vibe coding as a language-design problem rather than just an
editor workflow. Its architecture separates Intent, Core and optional
Resolver. The goal is a complete general-purpose language, with complex
implementations built through explicit synthesis and independently checked
formal semantics. This is a research hypothesis, not a claim of existing
production capabilities or exclusive historical priority.

## Initial non-goals

- Deliver the whole general-purpose language in the first release.
- Guarantee implementation quality from a natural-language sentence.
- Prove arbitrary security, correctness or business requirements automatically.
- Make network access, cloud accounts or proprietary model APIs mandatory.
- Invent a package ecosystem before establishing a stable semantic core.

The name VYBINT combines “vibe” and “intent”; it is not a required acronym.
