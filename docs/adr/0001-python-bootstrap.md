# ADR 0001 — Python reference frontend

Status: provisional / implemented for 0.1

## Context
We need an inspectable parser with minimal setup, a fast design iteration cycle
and tests independent of externally hosted models.

## Decision
Use Python 3.11+ and the standard library. Implement a hand-written lexer,
recursive-descent declaration parser and Pratt expression parser.

## Consequences
Simple development and diagnostic control; no generated parser dependency.
The grammar and implementation must be maintained in tandem. Python recursion
and runtime performance are not a production hardening strategy. Reassess
implementation language when semantics, IR and performance needs stabilize.
