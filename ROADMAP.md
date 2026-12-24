# Engineering roadmap

VYBINT is a general-purpose language project, not a web-app generator or a
prompt-only DSL. Its three layers share one compiler infrastructure: Intent,
Core and Resolver. Version names and scope after the next milestone are
provisional; no dates or delivery guarantees.

| Milestone | Status | Deliverable | Acceptance gate |
| --- | --- | --- | --- |
| 0.1 — Foundation | Complete | Grammar, lexer, parser, AST and syntax CLI | 20 tests and four example checks pass on Python 3.11–3.13 |
| 0.2 — Semantic Core | Next | Name resolution, types, contract analysis, typed IR | Unknown/duplicate names, type errors and invalid assignments rejected; stable IR fixtures |
| 0.3 — Execution Model | Planned | Reference evaluator, basic functions, control flow and local state | Inventory and pure computations execute; contract failures and control-flow cases tested |
| 0.4 — AI Resolution | Planned | Mock-first inference, review, acceptance and locks | Unresolved/stale artifacts fail; candidate authority and provenance tested |
| 0.5 — Compiler Backend | Planned | Locked TypeScript backend and runtime boundary | Repeatable artifacts, semantic parity with evaluator, explicit numeric behavior |
| 0.6 — Developer Experience | Planned | Diagnostics, syntax highlighting, formatter and editor integration | Documented workflows, formatter round trips, editor fixtures |
| 0.7 — Expanded General-Purpose Core | Planned | Modules, collections, generics, error handling and interoperability | Multi-module programs, container and error semantics, interop tests |
| 0.8 — Advanced Systems | Planned | Explicit effects/capabilities, concurrency and async | Defined concurrency semantics and controlled effects, reproducible tests |
| 0.9 — Stabilization | Planned | Semantic conformance, optimization, security hardening and release tooling | Cross-backend corpus and documented limitations; compatibility candidates |
| 1.0 — Stable Language | Planned | Stable specification, compatibility policy and maintained ecosystem baseline | Conformance suite, reproducible release, documented security and maintenance process |

## Current evidence

The [first CI run](https://github.com/felipealfonsog/vybint-lang/actions/runs/51671980560)
passed on Python 3.11, 3.12 and 3.13. This verifies the current syntax frontend
only. A passing build is not evidence of executable semantics or verified AI code.

## First engineering sprint: 0.2

1. Review RFC 0001; decide scope, mutation semantics and numeric types.
2. Implement a symbol table and bind parameters, entity types and field paths.
3. Implement explicit static typing rules for expressions, assignments and returns.
4. Define legal contract placement, boolean predicates and unresolved policies.
5. Design a versioned, target-neutral typed IR schema and golden fixtures.
6. Add positive and negative semantic conformance tests, including unresolved
   inference, and establish clear diagnostic classes.

Do not develop model integration before deciding the acceptance boundary.
The next sprint must not claim execution or proof when only semantic checks
have been implemented. Subsequent versions may be reordered if the semantic
design reveals dependencies.
