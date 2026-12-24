# Compiler architecture

## Current implementation

`source → token stream → syntax AST → JSON / syntax diagnostic`

The lexer uses explicit token classes, longest operators before single-character
operators, and positional tracking. The recursive-descent parser handles
declarations and statements; Pratt parsing handles expressions efficiently, with
binding powers for precedence. Trees are JSON-compatible dictionaries carrying
node kind and start location. This is an intentionally small reference frontend,
not an optimizing compiler.

### Source organization

- `lexer.py`: tokens, lexical classes, diagnostic exception.
- `parser.py`: grammar implementation, expression precedence, AST construction.
- `cli.py`: deterministic offline command interface.
- `tests/`: syntax, examples, precedence, diagnostics and CLI checks.

### Known limitations

The parser has no recovery after an error and no resource limits for deeply
nested input. The prototype is not hardened for untrusted public input. AST
nodes omit end spans and IDs; formatting/comments are discarded. There is no
symbol table, type checker, runtime or code generation. The package is a
development prototype.

## Three-layer model

- **Intent:** declarative goals, constraints and unresolved requirements.
- **Core:** deterministic, typed program semantics and executable behavior.
- **Resolver:** an optional synthesis service that produces untrusted candidate
  source or typed IR; explicit acceptance is separate from compilation.

These layers share compiler infrastructure. The current prototype implements
the syntax frontend only. Complete Core programs should compile offline once
the backend exists. The compiler must never implicitly call a model.

## Planned stages and boundaries

| Stage | Input → output | Trust boundary |
| --- | --- | --- |
| Parse | source → syntax AST | syntax only |
| Resolve names | AST → bound tree | unique names and scopes |
| Type/effect analysis | bound tree → typed IR | types, authorization model |
| Intent extraction | unresolved nodes → request | explicit model boundary |
| Resolver | request → candidate | untrusted model output |
| Acceptance | candidate → pinned source/IR | human/policy review |
| Verification | typed IR → evidence report | defined properties only |
| Backend | validated IR → target artifact | deterministic pinned toolchain |

The semantic pipeline must be the same for handwritten and generated code.
Generated source must not bypass parsing, type checking or capability controls.
Model prose cannot grant permissions. A future interpreter/reference evaluator
would establish semantics independently from the first code generator.

## IR design proposal

A typed, target-neutral IR should represent entity definitions, typed values,
symbol references, control-flow blocks, explicit mutations, effect declarations,
contract predicates, unresolved holes and source/provenance spans. An initial
JSON representation is useful for debugging; a well-defined schema and
versioning are required before external consumption.

## Backend decision

TypeScript is a proposed first target due to web application ecosystems and fast
iteration. TypeScript alone cannot enforce VYBINT runtime contracts, numeric
semantics or authorization. A generated runtime and verifier must explicitly
handle these requirements. Python is the bootstrap implementation language,
not a prescribed output target. Rust or another systems language can be
considered once the IR and semantic model stabilize.

## Determinism and reproducibility

Given identical normalized source, accepted artifact content, compiler/runtime
versions, build settings and dependency lock inputs, a deterministic backend
should yield identical defined outputs, excluding explicitly documented
nondeterministic metadata. This is an acceptance criterion, not a property
already demonstrated for a backend.

## Security boundary

Future generated code should be evaluated with minimal filesystem/network
permissions, immutable inputs where feasible, bounded resources and no inherited
secrets. A parser is not a sandbox. Human review, static analysis and sandboxing
are complementary defenses, not a proof of policy compliance.
