# ADR 0003 — Three-layer general-purpose language model

Status: accepted as a design direction; implementation is partial.

## Context

Vibe coding currently happens mainly outside the programming language. VYBINT
should make human intent and formal implementation coexist without making
ordinary software compilation depend on stochastic inference.

## Decision

1. **Intent** captures objectives, constraints and requirements as inspectable data.
2. **Core** defines deterministic, typed general-purpose executable semantics.
3. **Resolver** proposes source or typed IR for explicit unresolved intent.

These responsibilities share one compiler infrastructure. The Resolver is
optional for complete Core programs and cannot bypass type, effect, contract,
or approval gates. A reproducible build consumes accepted pinned artifacts.

## Consequences

The foundational frontend recognizes intent, declarations, contracts and
inference holes. It does not implement execution, static semantics, or model
integration yet. Later releases must expand the Core to modules, functions,
control flow, collections, error handling, concurrency, and interoperable
runtime capabilities. Language-level design must precede large-system synthesis.
