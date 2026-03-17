#!/usr/bin/env python3
"""Render a minimal arkworks dependency block and starter imports."""

from __future__ import annotations

import argparse
import sys


CURVE_CRATES = {
    "bn254": {"crate": "ark-bn254", "imports": ["Bn254", "Fr"]},
    "bls12-381": {"crate": "ark-bls12-381", "imports": ["Bls12_381", "Fr"]},
    "bls12-377": {"crate": "ark-bls12-377", "imports": ["Bls12_377", "Fr"]},
    "pallas": {"crate": "ark-pallas", "imports": ["Fr"]},
    "vesta": {"crate": "ark-vesta", "imports": ["Fr"]},
    "ed-on-bls12-381": {"crate": "ark-ed-on-bls12-381", "imports": ["Fr"]},
}


def add_dep(deps: dict[str, str], name: str, spec: str) -> None:
    deps.setdefault(name, spec)


def build_deps(args: argparse.Namespace) -> dict[str, str]:
    deps: dict[str, str] = {}
    add_dep(deps, "ark-std", '"0.5"')
    add_dep(deps, "ark-ff", '"0.5"')
    add_dep(deps, "ark-serialize", '{ version = "0.5", features = ["derive"] }')

    if args.curve or args.proof == "groth16" or args.poly_commit:
        add_dep(deps, "ark-ec", '"0.5"')

    if args.curve:
        crate_name = CURVE_CRATES[args.curve]["crate"]
        add_dep(deps, crate_name, '"0.5"')

    if args.r1cs or args.gadgets or args.proof == "groth16":
        add_dep(deps, "ark-relations", '"0.5"')

    if args.gadgets:
        add_dep(deps, "ark-r1cs-std", '"0.5"')

    if args.poly or args.poly_commit:
        add_dep(deps, "ark-poly", '"0.5"')

    if args.poly_commit:
        add_dep(deps, "ark-poly-commit", '"0.5"')

    if args.crypto_primitives:
        add_dep(deps, "ark-crypto-primitives", '"0.5"')

    if args.proof == "groth16" or args.snark_trait:
        add_dep(deps, "ark-snark", '"0.5"')

    if args.proof == "groth16":
        add_dep(deps, "ark-groth16", '"0.5"')

    add_dep(deps, "rand", '"0.8"')
    return deps


def build_imports(args: argparse.Namespace) -> list[str]:
    imports: list[str] = []

    if args.curve:
        crate_name = CURVE_CRATES[args.curve]["crate"]
        requested_imports = CURVE_CRATES[args.curve]["imports"]
        module_name = crate_name.replace("-", "_")
        if len(requested_imports) == 1:
            imports.append(f"use {module_name}::{requested_imports[0]};")
        else:
            joined = ", ".join(requested_imports)
            imports.append(f"use {module_name}::{{{joined}}};")

    if args.r1cs or args.gadgets or args.proof == "groth16":
        imports.append(
            "use ark_relations::r1cs::{ConstraintSynthesizer, ConstraintSystemRef, SynthesisError};"
        )

    if args.gadgets:
        imports.extend(
            [
                "use ark_r1cs_std::{alloc::AllocVar, eq::EqGadget, fields::fp::FpVar};",
            ]
        )

    if args.proof == "groth16":
        imports.append("use ark_groth16::Groth16;")

    if args.snark_trait or args.proof == "groth16":
        imports.append("use ark_snark::SNARK;")

    if args.crypto_primitives:
        imports.append("use ark_crypto_primitives as crypto_primitives;")

    if args.poly:
        imports.append("use ark_poly::DenseUVPolynomial;")

    if args.poly_commit:
        imports.append("use ark_poly_commit as poly_commit;")

    return imports


def render_deps(deps: dict[str, str]) -> str:
    lines = ["[dependencies]"]
    for name in sorted(deps):
        lines.append(f"{name} = {deps[name]}")
    return "\n".join(lines)


def render_notes(args: argparse.Namespace) -> list[str]:
    notes = [
        "# Notes",
        "# - Keep arkworks crate versions in a compatible family.",
        "# - Core crates are currently documented on 0.5.x.",
        "# - Legacy ecosystem crates such as ark-marlin and ark-sponge may need manual curation.",
    ]
    if args.proof == "groth16" and not args.curve:
        notes.append("# - Add a concrete pairing-friendly curve crate before compiling.")
    return notes


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Render a starter dependency block and imports for a current arkworks stack."
    )
    parser.add_argument("--curve", choices=sorted(CURVE_CRATES), help="Concrete curve crate to add.")
    parser.add_argument(
        "--proof",
        choices=["none", "groth16"],
        default="none",
        help="Proof system to include. Legacy systems such as Marlin must be curated manually.",
    )
    parser.add_argument("--r1cs", action="store_true", help="Include ark-relations.")
    parser.add_argument("--gadgets", action="store_true", help="Include ark-r1cs-std gadgets.")
    parser.add_argument("--poly", action="store_true", help="Include ark-poly.")
    parser.add_argument("--poly-commit", action="store_true", help="Include ark-poly-commit.")
    parser.add_argument(
        "--crypto-primitives",
        action="store_true",
        help="Include ark-crypto-primitives.",
    )
    parser.add_argument("--snark-trait", action="store_true", help="Include ark-snark.")
    parser.add_argument(
        "--format",
        choices=["full", "deps", "imports"],
        default="full",
        help="Select the rendered output shape.",
    )
    args = parser.parse_args()

    deps = build_deps(args)
    imports = build_imports(args)

    if args.format == "deps":
        print(render_deps(deps))
        return 0

    if args.format == "imports":
        if imports:
            print("\n".join(imports))
        return 0

    print(render_deps(deps))
    print()
    for line in render_notes(args):
        print(line)

    if imports:
        print()
        print("// Starter imports")
        for line in imports:
            print(line)

    return 0


if __name__ == "__main__":
    sys.exit(main())
