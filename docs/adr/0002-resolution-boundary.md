# ADR 0002 — Separate inference from builds

Status: proposed

The compiler should not invoke stochastic model generation implicitly.
Represent inference as explicit unresolved nodes and accept only reviewed,
content-pinned implementations in locked builds. This enables a provider-free
compiler, artifact traceability and testable trust boundaries.

Trade-off: an extra resolution/approval phase introduces friction. The user
experience must make that phase transparent without sacrificing review.
