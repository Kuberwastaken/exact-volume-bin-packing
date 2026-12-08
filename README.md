# Unbounded additive gaps in exact-volume three-item bin packing

A Lean 4 proof disproving [Conjecture 9.1 of Yuan, Teng and Sun](https://hexagonmath.org/pdf/2610.00395v1#page=15).

**Theorem.** For every integer `c ≥ 0`, there is a labelled instance of `3m` items with sizes in `(1/4, 1/2)`, total size exactly `m`, and configuration-LP optimum exactly `m`, for which no integral packing into `m+c` unit bins exists. The conjecture is the `c = 1` case of the proposed upper bound. Its matching formulation asks for at least `m−2` disjoint triples of nonpositive centered sum.

![Construction diagram for the exact-volume bin-packing gap](figures/exact-volume-gap.svg)

The figure shows the exact-volume padding gadget and the relation between matching deficit and extra bins. It is not a small numerical witness. See [figure notes and render commands](figures/README.md) or download the [PNG](figures/exact-volume-gap.png). The proof starts with a five-item gap construction, fills its fractional rows using private tokens and ballast, then encodes the full rows by triples while preserving a gap. See the [mathematical proof](PROOF.md) for the construction and counting arguments.

## Authors' v2 and the volume-completion proof

Yuan, Teng and Sun have since posted [v2 of their paper](https://hexagonmath.org/2610.00395v2) (Additive Rounding for LP-Tight Three-Item Bin Packing, 7 December 2026). Its Section 9 gives a volume-completion proof of this exact-volume unboundedness theorem and cites this repository's Zenodo release ([doi:10.5281/zenodo.24869188](https://doi.org/10.5281/zenodo.24869188)). Per the v2 author comments, this resolves the conjecture stated in v1. The Lean proof here is a separate, machine-checked argument for the same statement.

## Start here

| File | Purpose |
| --- | --- |
| [PackingStatement.lean](PackingStatement.lean) and [ExactPacking.lean](ExactPacking.lean) | The original matching statement, its formal negation and the stronger unbounded matching deficit. |
| [NormalizedPacking.lean](NormalizedPacking.lean) | The exact-volume bin-packing theorem and the lower bound against every feasible fractional cover, not only full triples. |
| [PROOF.md](PROOF.md) | Human-readable argument and proof map. |
| [Context](docs/CONTEXT.md) | What is new here, the closest existing results and a check against a published gap-one instance. |
| [Prior-art audit](audit/PRIOR-ART.md) and [volume calculation](audit/published-volume-deficit.md) | Search scope, earlier work, and the missing equality in the closest published construction. |
| [Verification notes](audit/independent-verification.md) | Statement comparison, kernel replay and trusted axioms. |
| [GitHub handoff](docs/PUBLISHING.md) | What to inspect and how to push an unpacked copy. |

## Reproduce

Use [elan](https://github.com/leanprover/elan) or put the official Lean **4.34.1** binary directory on PATH, plus Python 3 and Git. The Lean version is pinned in [lean-toolchain](lean-toolchain), and the mathlib commit and transitive pins are in [lake-manifest.json](lake-manifest.json). Dependency retrieval and the first build need network access.

```sh
python3 scripts/verify_upstream.py
python3 scripts/check_published_example.py
python3 scripts/cache_modules.py
lake build NormalizedPacking
lake env leanchecker -v ExactPacking
lake env leanchecker -v NormalizedPacking
```

The end-to-end declarations are `ExactPacking.refute_conjecture_9_1` and `NormalizedPacking.unbounded_normalized_gap`. Their `#print axioms` output lists only `propext`, `Classical.choice` and `Quot.sound`. See the [clean build log](clean-build.log), [kernel replay](audit/clean-kernel-replay.log) and [axiom output](audit/independent-axioms.log). The published-instance check is a separate exact-arithmetic regression for the distinction between zero-sum and nonpositive triples; the Lean theorems do not depend on it.

## Attribution and scope

- **OpenAI** supplies the starting five-item gap and its Lean verification at [commit `231fff3`](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/lean). The 44 Lean files under [`OAI/`](OAI/) are its dependency closure. One umbrella import in `Model.lean` is narrowed; the original declarations and proofs are preserved. The [upstream Apache 2.0 license](OAI/LICENSE) and [source-blob manifest](audit/upstream-blobs.json) are included. That license covers the vendored files. The new material in this repository is licensed under the Apache License 2.0 ([LICENSE](LICENSE)).
- **Ilan Doron-Arad** already proved an unbounded gap for three items per bin and developed the load-state approach that motivates the triple encoding here. The new restriction is exact total volume, which his published hard family does not satisfy. See [Doron-Arad §§2 and 4.2](https://arxiv.org/html/2611.09447v1) and the [strict volume-deficit calculation](audit/published-volume-deficit.md).
- This is a formal existence result. No small list of counterexample sizes, absolute priority claim, peer review, new asymptotic gap rate, or algorithm speedup is asserted.
