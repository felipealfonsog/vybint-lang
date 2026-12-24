# VYBINT language specification

Version: 0.1 draft. This document separates implemented syntax from intended
semantics. Statements marked **proposed** are not checked by the current parser.

## Lexical model

Source is UTF-8. Identifiers use ASCII letters, digits and underscores, starting
with a letter or underscore. Keywords are reserved. Whitespace is spaces, tabs,
CR and LF. Line comments begin with `//`. Strings use JSON-style double quotes
and escapes. Integers and decimal literals are unsigned lexically; unary minus
is a separate operator. The AST retains numeric literal spelling as a string.
A program contains one `app` declaration and must end at EOF.

Reserved words: `app intent entity behavior interface constraint ensure require
emit return infer from text integer decimal boolean true false and or not`.
`from` is reserved for future use.

[Formal grammar](../grammar/vybint.ebnf) defines the syntactic subset. The lexer
and parser implement that subset. Diagnostics report one-based line and column
of the offending token; tabs count as one character, not expanded display width.

## Declarations and types

| Form | Syntax now | Intended meaning (proposed) |
| --- | --- | --- |
| `app A { ... }` | Root | Application/module scope |
| `intent "…";` | String | Non-executable goal metadata |
| `entity X { ... }` | Record fields | Named record type |
| `stock: integer >= 0;` | Field restriction | Invariant on valid entity state |
| `behavior f(x: integer) -> integer` | Typed signature | Callable behavior |
| `interface { ... }` | Named expressions | Presentation configuration, not generated UI |
| `constraint { require "…"; }` | Policy strings | Unresolved policy obligations |

Primitive type names are `text`, `integer`, `decimal`, and `boolean`.
Named types are also syntactically allowed. Numeric representation, overflow,
decimal precision and rounding require an explicit future specification; a
backend must not silently substitute binary floating point for decimal.
An omitted return type is proposed to represent an effectful, no-result
behavior. Type existence, uniqueness, assignability and return completeness
are not checked today.

## Expressions

| Precedence (high to low) | Operators | Associativity |
| --- | --- | --- |
| 7 | unary `-`, `not` | right |
| 6 | `*`, `/` | left |
| 5 | `+`, `-` | left |
| 4 | `<`, `>`, `<=`, `>=` | left |
| 3 | `==`, `!=` | left |
| 2 | `and` | left |
| 1 | `or` | left |

Parentheses override precedence. Field paths use dotted identifiers. Calls,
arrays, imports, loops, generic types and string interpolation are outside the
current subset. The parser accepts relational chains as nested binary nodes;
the semantic checker should reject incompatible operand types. Boolean
short-circuit behavior and arithmetic semantics remain proposed.

## Behavior and contracts (proposed)

- `require expr;`: precondition obligation, assessed at behavior entry.
- `ensure expr;`: postcondition obligation, assessed on successful exit.
- `path = expr;`, `+=`, `-=`: typed state changes subject to effect and
  invariant rules.
- `return expr;`: behavior result.
- `emit expr;`: explicitly declared observable effect, not a current output API.
- `infer "…";`: unresolved implementation request; a build must fail until it
  is replaced by an accepted artifact in a future compiler.

The initial parser accepts contracts anywhere in the statement list. A
semantic pass should enforce legal placement, flow, boolean predicates,
mutation authority and return paths. Contracts must not be confused with
single-line assertions or with guarantees of transactional rollback. Treatment
of failure, atomicity, `old()` bindings and concurrency are open questions.

## Verification vocabulary

Syntax acceptance is not type safety. Type safety is not functional
correctness. Runtime checks are not formal proofs. Each future diagnostic or
report should identify the evidence level. Natural language policy strings
remain unresolved until deliberately formalized and independently accepted.

## General-purpose evolution (proposed)

The current subset is deliberately narrow. Later versions should introduce
functions and calls, local bindings, control flow, modules, collections,
error handling, interoperability and eventually explicit concurrency and
effects. These require separate semantic decisions; anticipated keywords are
not part of the grammar until an RFC, implementation and tests establish them.

## Conformance

For 0.1, a conforming frontend accepts the grammar, emits structurally stable
AST nodes, rejects malformed input and preserves source locations. The current
AST is experimental and not a stable interchange format. Future conformance
tests should separate positive/negative syntax, typing, execution, and
verification corpora.
