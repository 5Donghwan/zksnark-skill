# Implementation Playbook

## Contents

1. Native algebra
2. Circuit and gadget work
3. Proof-system wiring
4. Interop and artifact handling
5. Performance pass

## Native algebra

Use this path for finite-field, curve, pairing, or polynomial logic that exists outside the circuit.

1. Choose the concrete field or curve crate first.
2. Define small type aliases near the boundary of the module.
3. Implement the plain relation before thinking about gadgets.
4. Add algebraic identity tests and serialization round trips.
5. Check all inversions, divisions, and domain-size assumptions explicitly.

## Circuit and gadget work

Use this path when the relation must be proven, not just computed.

1. Write a native reference function for the same relation.
2. Define a circuit struct with explicit public inputs and witnesses.
3. Implement `ConstraintSynthesizer<F>`.
4. Allocate values with the correct visibility:
   - `new_input` for public inputs
   - `new_witness` for private data
   - `new_constant` for fixed parameters
5. Enforce every witness-dependent relation in the constraint system.
6. Add one satisfied test and at least one intentionally unsatisfied test.

Minimal skeleton:

```rust
use ark_relations::r1cs::{ConstraintSynthesizer, ConstraintSystemRef, SynthesisError};
use ark_r1cs_std::{eq::EqGadget, fields::fp::FpVar};

#[derive(Clone)]
pub struct ExampleCircuit<F: ark_ff::PrimeField> {
    pub public_input: F,
    pub witness: F,
}

impl<F: ark_ff::PrimeField> ConstraintSynthesizer<F> for ExampleCircuit<F> {
    fn generate_constraints(self, cs: ConstraintSystemRef<F>) -> Result<(), SynthesisError> {
        let public_input = FpVar::<F>::new_input(cs.clone(), || Ok(self.public_input))?;
        let witness = FpVar::<F>::new_witness(cs, || Ok(self.witness))?;
        witness.enforce_equal(&public_input)?;
        Ok(())
    }
}
```

## Proof-system wiring

Keep setup, proof generation, and verification in a separate module from the circuit itself.

1. Keep public input ordering stable and documented in one place.
2. Use deterministic test RNGs only in tests.
3. Serialize keys and proofs canonically when they cross process boundaries.
4. Add a tampering test that mutates a public input, proof, or verifying key path and expects failure.
5. If the user asks for a generic abstraction, wrap proof systems behind `ark-snark` traits only after the concrete version works.

Groth16-specific habits:

- Keep circuit setup independent from witness construction.
- Avoid hidden conversions between scalar fields and byte encodings.
- Prefer small helper functions such as `setup`, `prove`, and `verify`.

Marlin-specific note:

- Current docs expose an older release line.
- The docs also note structural requirements on supported R1CS instances, including square matrices and public input size constraints.
- Verify these preconditions before committing to Marlin in a new codebase.

## Interop and artifact handling

Use this path when artifacts leave Rust or must match another prover or verifier.

1. Document endianness, field-element normalization, and compression choices.
2. Reject non-canonical points and field elements on input.
3. If interoperating with EVM or Circom-style tooling, write round-trip tests at the serialization boundary.
4. Keep proof objects and verifying keys versioned at the application layer.

## Performance pass

Do this only after correctness is established.

1. Measure constraint count before micro-optimizing.
2. Reduce redundant allocations and repeated conversions.
3. Enable parallel features only when the target environment benefits from them.
4. Optimize native preprocessing separately from circuit code.
5. Re-run all negative tests after optimization changes.
