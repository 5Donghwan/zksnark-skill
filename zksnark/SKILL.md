---
name: zksnark
description: Rust zkSNARK and zero-knowledge engineering skill with the arkworks ecosystem. Use when Codex must work with arkworks-rs or related crates such as ark-ff, ark-ec, ark-serialize, ark-poly, ark-poly-commit, ark-relations, ark-r1cs-std, ark-crypto-primitives, ark-snark, ark-groth16, ark-marlin, or ark-sponge; when implementing Groth16/Marlin-style proving systems, circuits, gadgets, Poseidon/Merkle/hash logic, field or group algorithms, canonical serialization, or Rust interoperability around zk systems. Treat arkworks as research/prototyping tooling unless the user explicitly accepts production risk.
---

# zkSNARK

Implement research-grade zero-knowledge systems and supporting algebra in Rust with the arkworks ecosystem.
Route each request to the smallest relevant subset of crates, keep compatibility families coherent, and verify algebraic invariants with tests before optimizing.
Treat `SKILL_DIR` as the absolute path of this skill directory when invoking bundled scripts.

## Quick Routing

Choose one primary lane first.

- Native algebra, serialization, or curve arithmetic:
  Read `references/ecosystem-map.md`.
- Circuits or gadgets over R1CS:
  Read `references/ecosystem-map.md` and `references/implementation-playbook.md`.
- Proof-system wiring, setup/prove/verify flows, or polynomial commitments:
  Read `references/ecosystem-map.md` and `references/implementation-playbook.md`.
- Soundness review, missing constraints, subgroup issues, or public input ordering:
  Read `references/math-crypto-checklist.md`.
- New crate bootstrap or dependency snippet generation:
  Run `scripts/render_arkworks_scaffold.py --help`.

## Working Rules

1. Classify the task before coding.
   Decide whether it is native algebra, circuit code, proof-system glue, or protocol integration. Do not mix those layers accidentally.

2. Keep compatibility families coherent.
   Most core arkworks crates currently publish in the `0.5` line, while some ecosystem crates such as `ark-marlin` and `ark-sponge` are still documented on older lines. Avoid mixing release families unless compatibility is checked explicitly.

3. Separate native values from in-circuit variables.
   Use `ark-ff` and `ark-ec` types for off-circuit computation and `ark-r1cs-std` gadgets inside constraints. Do not call native arithmetic where a gadget constraint is required.

4. Make invariants explicit.
   Write down field modulus assumptions, subgroup requirements, public input order, transcript or domain-separation rules, and trusted-setup requirements before implementation.

5. Prefer canonical encoding at boundaries.
   Use `CanonicalSerialize` and `CanonicalDeserialize` for persisted or networked objects. Reject malformed or non-canonical inputs.

6. Prove correctness with tests, not inspection.
   Add positive, negative, and round-trip tests. For circuits, test both satisfaction and intentional failure. For proofs, test verification failure under tampering.

7. Treat performance work as second pass.
   Get a minimal correct version first. Then profile hotspots, constraint counts, and MSM or FFT behavior.

## Standard Workflow

### 1. Select the stack

Match the request to crates with `references/ecosystem-map.md`.
If the user names a curve or proving system, lock that choice early.

### 2. Sketch the minimal API

Define native types, witness and public inputs, constraint boundaries, and serialized artifacts.
If the code needs a starter manifest or imports, run:

```bash
python3 "$SKILL_DIR/scripts/render_arkworks_scaffold.py" --curve bn254 --proof groth16 --r1cs --gadgets
```

### 3. Implement the native model first

Write the plain Rust arithmetic or cryptographic relation first when feasible.
Use it as a reference model for circuit and proof tests.

### 4. Mirror the relation in constraints

Implement `ConstraintSynthesizer<F>` and allocate variables deliberately:

- public inputs only for values that verifiers must see
- witnesses for private values
- constants for fixed parameters

### 5. Wire proving and verification

Keep setup, prove, and verify code isolated from circuit logic.
Document the exact order and shape of public inputs.

### 6. Validate with adversarial tests

Use `references/math-crypto-checklist.md`.
Tamper with witnesses, public inputs, encodings, and proofs to confirm failure paths.

## Common Patterns

### Circuit or gadget request

- Start with a native relation.
- Re-express it with `ark-relations` and `ark-r1cs-std`.
- Expose only stable public inputs.
- Add a satisfied test and at least one unsatisfied test.

### Groth16 request

- Pick the curve crate explicitly.
- Keep circuit definition independent from setup, prove, and verify glue.
- Preserve public input ordering exactly between prover and verifier.
- Prefer compact helper functions over embedding protocol logic in tests.

### Hash, Merkle, or Poseidon request

- Use `ark-crypto-primitives` for supported primitives and gadgets.
- If the request depends on sponge crates such as `ark-sponge`, check version compatibility before adding dependencies because those crates may trail the core `0.5` line.

### Polynomial commitment or AHP request

- Model polynomials with `ark-poly`.
- Use `ark-poly-commit` only after the polynomial domain and commitment scheme requirements are explicit.
- Keep evaluation-domain assumptions and opening-point conventions documented.

## Review Focus

Before finishing, check these failure modes:

- missing constraint that lets an invalid witness pass
- public and private input mix-up
- subgroup or cofactor issue after point deserialization
- non-canonical serialization acceptance
- incompatible crate versions across `ark-*` dependencies
- hidden assumption about field size, power-of-two domain, or SRS shape

Use `references/math-crypto-checklist.md` for the full review pass.
