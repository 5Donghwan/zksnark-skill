# Arkworks Ecosystem Map

## Contents

1. Compatibility notes
2. Core crates
3. Route by request
4. Suggested bundles

## Compatibility notes

As of 2026-03-17, the current docs.rs pages expose `0.5.x` for core crates such as `ark-ff`, `ark-r1cs-std`, `ark-groth16`, and `ark-crypto-primitives`.
Some ecosystem crates, notably `ark-marlin` and `ark-sponge`, still document older `0.3.x` lines.
Treat this as a compatibility boundary and verify before mixing families.

## Core crates

| Crate | Use it for | Notes |
| --- | --- | --- |
| `ark-std` | Shared utilities, RNG adapters, optional parallel helpers | Prefer this for arkworks-facing utility code instead of ad hoc compatibility shims. |
| `ark-ff` | Prime fields, extension fields, field traits, random sampling | Start here for finite-field arithmetic. |
| `ark-ec` | Group operations, pairings, MSM, affine/projective types | Use with a concrete curve crate. |
| `ark-serialize` | Canonical byte encoding and decoding | Use at storage and network boundaries. |
| `ark-bn254`, `ark-bls12-381`, `ark-bls12-377`, `ark-pallas`, `ark-vesta`, `ark-ed-on-bls12-381` | Concrete curves and scalar/base fields | Choose one curve crate explicitly; do not hide curve choice deep in helpers. |
| `ark-poly` | Dense or sparse polynomials and evaluation domains | Use for FFT domains, interpolation, and polynomial APIs. |
| `ark-poly-commit` | Polynomial commitment schemes | Pick only after the commitment scheme and domain assumptions are explicit. |
| `ark-relations` | `ConstraintSynthesizer`, R1CS core types, namespaces | Foundation for circuit definitions. |
| `ark-r1cs-std` | Constraint gadgets such as `FpVar`, booleans, equality, selects | Use for in-circuit variables and gadget composition. |
| `ark-crypto-primitives` | Hashes, Merkle trees, commitments, signatures, and gadgets when available | Prefer this before hand-rolling standard primitives. |
| `ark-snark` | Common trait interface for proof systems | Useful for generic setup, prove, verify abstractions. |
| `ark-groth16` | Groth16 proving system | Circuit-specific trusted setup; good default if the user asks for a succinct pairing-based SNARK in current core versions. |
| `ark-marlin` | Marlin preprocessing zkSNARK | Current docs show an older release line; keep version compatibility under explicit control. Marlin also imposes shape constraints on supported R1CS instances. |
| `ark-sponge` | Sponge and Poseidon-style infrastructure | Current docs show an older release line; verify compatibility before adding it to a `0.5` stack. |

## Route by request

- Finite-field arithmetic, FFTs, polynomials, interpolation:
  Start with `ark-ff` and `ark-poly`.
- Curves, MSMs, pairings, point serialization:
  Start with `ark-ec`, `ark-serialize`, and one curve crate.
- Circuit or gadget implementation:
  Start with `ark-relations`, `ark-r1cs-std`, and the curve field crate.
- Merkle trees, hashes, or signatures:
  Start with `ark-crypto-primitives`; add `ark-r1cs-std` when the logic must run inside a circuit.
- Proving system glue:
  Add `ark-snark` and the chosen proof system crate after the circuit interface is stable.
- Marlin or Poseidon sponge requests:
  Stop and inspect version compatibility first because these often touch the older ecosystem line.

## Suggested bundles

### Native algebra bundle

```toml
ark-std = "0.5"
ark-ff = "0.5"
ark-ec = "0.5"
ark-serialize = { version = "0.5", features = ["derive"] }
```

Add one concrete curve crate such as `ark-bn254 = "0.5"`.

### Circuit bundle

```toml
ark-std = "0.5"
ark-ff = "0.5"
ark-relations = "0.5"
ark-r1cs-std = "0.5"
ark-serialize = { version = "0.5", features = ["derive"] }
```

Add a curve crate when the circuit field must be named explicitly.

### Groth16 bundle

```toml
ark-std = "0.5"
ark-ff = "0.5"
ark-ec = "0.5"
ark-serialize = { version = "0.5", features = ["derive"] }
ark-relations = "0.5"
ark-r1cs-std = "0.5"
ark-snark = "0.5"
ark-groth16 = "0.5"
```

Add one pairing-friendly curve crate such as `ark-bn254 = "0.5"` or `ark-bls12-381 = "0.5"`.

### Polynomial-commitment bundle

```toml
ark-std = "0.5"
ark-ff = "0.5"
ark-poly = "0.5"
ark-poly-commit = "0.5"
ark-serialize = { version = "0.5", features = ["derive"] }
```

Add `ark-ec` and a curve crate when the chosen scheme requires them explicitly.
