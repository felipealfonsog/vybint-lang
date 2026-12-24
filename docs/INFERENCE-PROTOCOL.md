# Inference protocol

Status: design proposal; no resolver or lock implementation exists in 0.1.

## Resolution is not compilation

VYBINT should distinguish a deliberate resolution operation from an offline
deterministic build. The resolver proposes code within a declared boundary.
The compiler consumes reviewed, pinned artifacts and never invokes a model
implicitly. The user must explicitly authorize external sharing of project
context before a provider is invoked.

### Proposed commands (not implemented)

- `vybint resolve file.vybi`: extract holes and ask a configured provider.
- `vybint review`: inspect candidate source, diff, permissions and evidence.
- `vybint build --locked`: reject stale, missing or unaccepted resolutions.

### Request envelope (illustrative)

```json
{
  "schema": "vybint.inference.request/0.1-draft",
  "hole_id": "Support.classify",
  "intent": "Propose a deterministic classification function.",
  "signature": {"parameters": [{"name": "message", "type": "text"}], "result": "text"},
  "allowed_effects": [],
  "context_digest": "sha256:<computed digest>"
}
```

The request must contain only the minimum necessary context. Secrets, private
files, credentials and unrelated user data are excluded by default. Free-form
text and imported documentation are untrusted.

### Candidate and lock design

A candidate should include source, declared effects, provider/model metadata
where available, request/schema version, context digest and candidate digest.
Acceptance records should bind approval to exact candidate bytes and verification
results. Hashes identify content; they do not establish trust or correctness.
Canonicalization and digest computation must be specified before implementation.

Build invalidation should cover changes to signatures, contracts, relevant
context, resolver schema, accepted candidate and toolchain inputs. The compiler
must validate accepted source again. The lock must not include raw secrets or
unnecessary raw provider prompts.

## Evidence levels

- **Unresolved:** no accepted implementation or policy formalization.
- **Syntax checked:** parsed successfully.
- **Type/effect checked:** defined static rules passed.
- **Tested:** named tests passed in a specified environment.
- **Proved:** a specific property holds under stated assumptions and a specified
  proof system.

A generated implementation can reach a given level only by performing the
corresponding checks. Passing tests cannot justify a generic “proved secure”
claim.

## Failure behavior

Provider timeout, refusal, incomplete candidate, schema mismatch, validation
failure and denied review must not produce an accepted build silently.
No fallback provider without an explicit user configuration. No runtime
execution of a response while evaluating it.
