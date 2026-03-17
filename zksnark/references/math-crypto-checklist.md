# Math And Crypto Checklist

## Contents

1. Algebraic assumptions
2. Circuit soundness
3. Proof-system correctness
4. Serialization and subgroup safety
5. Minimum tests

## Algebraic assumptions

- Check the exact field and curve being used.
- Check whether any inverse, division, or square root can fail.
- Check domain-size assumptions such as powers of two or evaluation-domain capacity.
- Check whether scalar-field and base-field types are ever mixed accidentally.
- Check whether transcript inputs need explicit domain separation.

## Circuit soundness

- Check that every witness-dependent statement becomes a constraint.
- Check that booleans, ranges, and selectors are constrained, not assumed.
- Check that constant parameters are loaded as constants rather than hidden witnesses.
- Check that public input ordering is fixed and documented.
- Check that no native-only branch computes a value that the circuit never constrains.

## Proof-system correctness

- Check trusted-setup or SRS assumptions and document them.
- Check that prover and verifier use the same circuit shape and public input order.
- Check that verification fails when a proof or public input is tampered with.
- Check proof-system-specific preconditions before coding around them.
- If using Marlin, check the documented R1CS shape restrictions before proceeding.

## Serialization and subgroup safety

- Check canonical serialization and deserialization at every artifact boundary.
- Check subgroup membership or cofactor issues after point deserialization.
- Check compression choices and endianness when crossing language boundaries.
- Check that malformed or non-canonical encodings are rejected.

## Minimum tests

- One happy-path native test.
- One serialization round-trip test.
- One happy-path circuit satisfaction test.
- One unsatisfied-circuit test.
- One prove and verify test.
- One negative verification test with tampering.
