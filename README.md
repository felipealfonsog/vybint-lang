# VYBINT

### An AI-native, general-purpose programming language for vibe coding

**From human intent to verified execution.**

[![Frontend CI](https://github.com/felipealfonsog/vybint-lang/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/felipealfonsog/vybint-lang/actions/workflows/ci.yml)
[![License: BSD-3-Clause](https://img.shields.io/badge/License-BSD--3--Clause-blue.svg)](LICENSE)
[![Foundation v0.1.0](https://img.shields.io/badge/Foundation-v0.1.0-informational.svg)](CHANGELOG.md)

**Official repository:** [felipealfonsog/vybint-lang](https://github.com/felipealfonsog/vybint-lang) · Pre-alpha · Language research & engineering

VYBINT (vibe + intent) is an experimental, AI-native, general-purpose
programming language designed from the ground up for vibe coding. It seeks to
combine human intent, formal programming semantics and AI-assisted software
synthesis in one coherent engineering model.

Its long-term ambition is to express and build complete, complex applications,
services, command-line tools, libraries and distributed systems without
sacrificing explicit architecture, correctness, security or reproducibility.
The original research question is how to make vibe coding a language-level
programming paradigm rather than an external prompting workflow.

The current release is a syntax frontend, not a full general-purpose runtime
or an AI synthesis engine. These are design goals, not current capabilities.

The foundational principle is simple:

> A model may propose an implementation. Only an explicit verification pipeline
> can establish which properties of that implementation have actually been checked.

VYBINT does not assume that natural language is executable, that an AI model is a
compiler oracle, or that a passing test proves arbitrary security properties.

---

## A first look

```vybint
app Inventory {
    intent "Manage inventory for a small business.";

    entity Product {
        name: text;
        stock: integer >= 0;
    }

    behavior sell(product: Product, quantity: integer) {
        require quantity > 0;
        require product.stock >= quantity;
        product.stock -= quantity;
        ensure product.stock >= 0;
    }
}
```

The prototype parses this program into a structured syntax tree. The future
compiler is intended to distinguish domain invariants, preconditions,
state transitions and postconditions. **Nothing in this release executes the
behavior or proves the contracts.**

Intent can also identify work that has not yet been implemented:

```vybint
behavior classify(message: text) -> text {
    infer "Propose a deterministic classification function.";
}
```

An inference request is a syntactic hole, not an implicit model call. The intended
production pipeline rejects unresolved holes and unapproved generated artifacts
rather than guessing at runtime.

## Engineering principles

- **Intent as data.** Natural-language intent has an explicit syntactic role and
  remains inspectable; it must not silently change executable semantics.
- **Formal core.** Types, contracts, scopes and effects define what software may do.
- **Explicit uncertainty.** Unresolved or non-formal requirements are reported;
  a compiler must not claim they are satisfied without relevant evidence.
- **Deterministic build boundary.** Approved generated artifacts are pinned and
  checked in a separate compilation step; model sampling is not reproducible
  compilation.
- **Provider independence.** The language frontend operates offline. A future
  resolver is an optional adapter, not a dependency of the language.
- **Secure by design.** Model outputs are untrusted input. Capabilities, validation,
  provenance and review gates belong in the architecture.

## Distinctive engineering direction

| Design capability | Purpose | v0.1 status |
| --- | --- | --- |
| Intent-first programming | Represent requirements in the language instead of relying only on external prompts | Explicit intent syntax |
| Semantic contracts | Express preconditions, postconditions and entity invariants | Parsed, not enforced |
| AI-assisted resolution | Resolve explicitly declared implementation holes | `infer` syntax only |
| Reproducible AI-assisted builds | Pin accepted candidates and compile without contacting the model | Proposed lock protocol |
| Implementation provenance | Trace source, candidate identity, approvals and evidence | Proposed |
| Evidence-based verification | Distinguish parsing, typing, testing and proof | Proposed |
| General-purpose core | Support complex software systems with or without inference | Foundational syntax subset |

VYBINT is designed for vibe coding, not limited to it. It is a research goal,
not a verified claim of being the first or only language of this kind. The
compiler must remain useful without an AI service. No automatic implementation
or verification should be claimed until its corresponding pipeline exists.

## Foundation status

| Component | Status |
| :--- | :--- |
| Language design and EBNF | Draft, included |
| Lexer and positioned diagnostics | Implemented |
| Recursive-descent / Pratt parser | Implemented |
| JSON abstract syntax tree | Implemented |
| CLI: tokens, parse, check | Implemented (syntax only) |
| Semantic analysis and type system | Proposed |
| Contract/effect checking | Proposed |
| AI resolver, manifest and artifact lock | Proposed |
| Typed IR, interpreter and code generation | Proposed |
| TypeScript backend, editor tooling | Proposed |

The foundational test suite contains 20 tests and checks four example programs.
The [first CI run](https://github.com/felipealfonsog/vybint-lang/actions/runs/51671980560)
passed on Python 3.11, 3.12 and 3.13. These results cover the syntax frontend,
not execution, contract enforcement or model integration.

## Quick start

Requirements: Python 3.11 or newer. No third-party runtime dependencies.

Clone the official repository:

```bash
git clone https://github.com/felipealfonsog/vybint-lang.git
cd vybint-lang
```

On Arch Linux, an existing Python 3.11+ installation and Git are sufficient for
running the dependency-free frontend directly. From the repository root:

```bash
# Run directly without installing anything on Linux/macOS
PYTHONPATH=src python3 -m vybint --version
PYTHONPATH=src python3 -m vybint check examples/inventory.vybi
PYTHONPATH=src python3 -m vybint tokens examples/inventory.vybi
PYTHONPATH=src python3 -m vybint parse examples/inventory.vybi

# Run the tests
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Optional editable installation in a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
vybint parse examples/inference.vybi
```

On Windows PowerShell, use `$env:PYTHONPATH = "src"` before direct module
invocation, or activate the virtual environment using
`.venv\Scripts\Activate.ps1`. Editable installation may require access to
the declared build dependency if setuptools is not already available.

The package name is provisional; it has not been reserved or published.

## Three-layer language model

| Layer | Responsibility |
| :--- | :--- |
| **VYBINT Intent** | Human goals, requirements, specifications and constraints |
| **VYBINT Core** | Typed, deterministic general-purpose programming and executable semantics |
| **VYBINT Resolver** | Optional AI-assisted synthesis, candidate generation and explicit resolution |

This is a separation of responsibilities, not three mandatory runtimes.
The compiler, typed IR, verification and backend infrastructure serve all
three layers. Core programs must be buildable without any AI provider.

## Compiler architecture

```mermaid
flowchart TD
    S["VYBINT source"] --> L["Lexer"]
    L --> P["Parser"]
    P --> A["Syntax AST"]
    A --> M["Semantic analysis + typed IR (planned)"]
    M --> H{"Unresolved intent?"}
    H -->|Yes| R["Isolated resolver (planned)"]
    R --> C["Candidate artifact + provenance"]
    C --> G["Review / acceptance gate"]
    G --> M
    H -->|No| V["Contracts, effects, validation (planned)"]
    V --> B["Deterministic backend (planned)"]
    B --> O["Target artifact"]
```

The implemented pipeline ends at the syntax AST. All later stages are proposed,
not features of the current CLI. A passing syntactic check means only that a
source file is accepted by the parser.

## Repository map

```text
.
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── ROADMAP.md
├── pyproject.toml
├── docs/
│   ├── MANIFESTO.md
│   ├── LANGUAGE.md
│   ├── ARCHITECTURE.md
│   ├── GOVERNANCE.md
│   ├── INFERENCE-PROTOCOL.md
│   ├── RFC-0001.md
│   └── adr/
├── grammar/vybint.ebnf
├── examples/
├── src/vybint/
├── tests/
└── .github/
```

| Read | Purpose |
| --- | --- |
| [Manifesto](docs/MANIFESTO.md) | Language philosophy and non-goals |
| [Language specification](docs/LANGUAGE.md) | Draft syntax and proposed semantics |
| [Grammar](grammar/vybint.ebnf) | Formal syntax reference |
| [Architecture](docs/ARCHITECTURE.md) | Compiler stages and trust model |
| [Inference protocol](docs/INFERENCE-PROTOCOL.md) | Proposed AI boundary and build locking |
| [RFC 0001](docs/RFC-0001.md) | Open design questions |
| [Roadmap](ROADMAP.md) | Staged delivery and acceptance criteria |
| [Governance](docs/GOVERNANCE.md) | Maintainer and contribution policy |

## Engineering roadmap

- **0.1 — Foundation:** grammar, lexer, parser, AST, syntax CLI and CI (complete).
- **0.2 — Semantic Core:** names, types, contracts and a versioned typed IR.
- **0.3 — Execution Model:** a reference evaluator and basic general-purpose constructs.
- **0.4 — AI Resolution:** a mock-first resolver, review and candidate locking.
- **0.5–0.9:** backend, tooling, expanded Core, systems features and stabilization.
- **1.0 — Stable Language:** documented semantics, compatibility and conformance.

See [ROADMAP.md](ROADMAP.md) for acceptance gates. Version numbers and scope
beyond the current milestone are provisional; no dates are promised.

## Development

The initial implementation favors simplicity, transparent diagnostics and a
dependency-free frontend over premature optimization. Grammar changes should
include matching parser changes, tests, and examples. New syntax is experimental
and may break before a stable language specification exists.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

VYBINT is released under the [BSD 3-Clause License](LICENSE).
Copyright (c) 2026, Felipe Alfonso González López.

The compiler license does not automatically determine the license of programs
written in VYBINT. Any redistributed runtime components, libraries or other
third-party material remain subject to their respective licenses.

## Project information

- Language: VYBINT
- Source extension: `.vybi`
- CLI: `vybint`
- Project status: pre-alpha
- Official project language: English
- Founder and maintainer: Felipe Alfonso González López
- Official repository: [felipealfonsog/vybint-lang](https://github.com/felipealfonsog/vybint-lang)
