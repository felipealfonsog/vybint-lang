# Engineering roadmap

Version names are provisional; no dates or delivery guarantees.

| Milestone | Deliverable | Acceptance gate |
| --- | --- | --- |
| 0.1 | Grammar and syntax frontend | All included positive/negative tests pass |
| 0.2 | Name resolution, types and typed IR | Unknown/duplicate names, type errors and invalid assignments rejected |
| 0.3 | Reference evaluator and contracts | Inventory behavior executes; negative preconditions and invariant violations tested |
| 0.4 | Explicit inference protocol | Mock resolver, candidate inspection, unresolved/stale artifacts rejected |
| 0.5 | Locked TypeScript backend | Repeatable artifact generation and semantic parity tests |
| 0.6 | Developer experience | Editor syntax highlighting, diagnostics, formatter and usable example |
| 1.0 | Stable specification | Compatibility policy, documented semantic rules, release/security process |

## First engineering sprint after 0.1

1. Review RFC 0001; settle mutation semantics and primitive numeric types.
2. Add symbol table and bind parameters/entity field paths.
3. Implement static type checking for expressions and assignment.
4. Check contract placement and predicate types.
5. Design a typed IR schema and golden fixtures.
6. Add tests for duplicates, unresolved names, incompatible assignment,
   wrong return types, and unresolved inference.

Do not develop model integration before deciding the acceptance boundary.
