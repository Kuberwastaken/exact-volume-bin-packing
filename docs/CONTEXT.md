# Context: what the exact-volume requirement changes

| Source | Proven scope |
| --- | --- |
| [Yuan, Teng and Sun, §9](https://hexagonmath.org/pdf/2610.00395v1#page=15) | Asks whether a configuration LP that fills exactly `m` bins on `3m` items always admits an integral solution using at most `m+1` bins. Their Theorem 1.1 handles pattern dimension at most ten. |
| [OpenAI, family 118](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Computability/BinPacking) | Establishes the source obstruction with five items per bin. |
| [Doron-Arad, §§2.1 and 4.2](https://arxiv.org/html/2611.09447v1) | Establishes an unbounded three-item gap and gives a load-state reduction. In its notation, summing target scores yields `volume(J) = M + (λ/4)(volume(I) − b)`, so the source slack is inherited. The hard family used in §4.2 is strictly underfilled; see the [calculation](../audit/published-volume-deficit.md). |
| This repository | Fills the source fractional configurations exactly without destroying the packing obstruction, then transfers it to the three-item setting. Thus total volume and configuration-LP value coincide even when the integral gap is unbounded. |

The [prior-art audit](../audit/PRIOR-ART.md) found no earlier disproof of this exact-volume statement in the sources checked. It is not a claim that previous work did not already establish an unbounded three-item gap more generally.

## Why feasible triples are not the same as full triples

For a size `s`, center it at `a = s − 1/3`. A three-item bin is feasible whenever its centered sum is **nonpositive**, even if the bin is not full. The exact-volume fractional witness uses **zero-sum** triples, but to lower-bound the integral optimum one must control all nonpositive triples.

Write `ν` for the largest number of disjoint nonpositive triples. Every pair fits, no four items fit, and the remaining items can be paired after a maximum triple matching. Thus the integral optimum is `m + ceil((m−ν)/2)`. In particular, a packing into `m+1` bins would require at least `m−2` disjoint feasible triples. The counterexample family rules out even that many in the `c = 1` specialization.

### An independent regression against the original paper

The authors' published two-scale instance in [§8.2](https://hexagonmath.org/pdf/2610.00395v1#page=14) has 36 items, LP optimum 12 and integral optimum 13. Its maximum zero-sum matching contains 8 triples, but its maximum nonpositive matching contains **11**. Counting only exact fills would incorrectly give an integral optimum of 14 and make the authors' own example look like a disproof.

Run `python3 scripts/check_published_example.py` from the repository root to check this distinction with labelled combinations and exact arithmetic. It is a **negative control**, not a numerical witness for the new theorem.
