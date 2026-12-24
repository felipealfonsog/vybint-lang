# Contributing

This is an initial design repository licensed under BSD-3-Clause. Use English
for source, comments, documentation, issues, RFCs and pull requests. Submit only
contributions you are authorized to distribute under the project license.

## Workflow

- Propose language changes as RFCs; record architectural decisions as ADRs.
- For a syntax feature, update grammar, parser, documentation, examples and tests.
- Keep proposed and implemented features explicitly separated.
- Prefer standard-library dependencies in the bootstrap.
- Include positive and negative cases, including source positions.
- Never commit credentials, provider tokens, generated private data or raw
  sensitive prompts.

## Local validation

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m vybint check examples/inventory.vybi
```

Use descriptive commits, focused pull requests and discussion of trade-offs.
Avoid claims of verification where only syntax or tests have been checked.
