# zkSNARK Skill

Reusable Codex skill for building and reviewing Rust zkSNARK and zero-knowledge code with the `arkworks` ecosystem.

This skill focuses on:

- `ark-ff`, `ark-ec`, `ark-serialize`
- `ark-poly`, `ark-poly-commit`
- `ark-relations`, `ark-r1cs-std`
- `ark-crypto-primitives`
- `ark-snark`, `ark-groth16`
- compatibility review for legacy crates such as `ark-marlin` and `ark-sponge`

## Install

After pushing this repository to GitHub, install it with:

```bash
npx skills add https://github.com/<your-github-username>/zksnark-skill --skill zksnark
```

## Included Skill

- `zksnark`

## What It Helps With

- implementing Rust circuits and gadgets with `ark-relations` and `ark-r1cs-std`
- wiring setup, proof generation, and verification with `ark-groth16`
- working with finite fields, curves, pairings, and polynomial commitments
- reviewing ZK code for soundness issues such as missing constraints and serialization bugs
- bootstrapping current `arkworks` dependency blocks with the included scaffold script

## Repository Layout

```text
.
├── README.md
├── LICENSE
└── zksnark/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    └── scripts/
```

## Notes

- The skill treats `arkworks` as research and prototyping tooling unless the user explicitly accepts production risk.
- The bundled scaffold script targets the current core `0.5` crate line and warns about older ecosystem crates that may need manual version curation.
