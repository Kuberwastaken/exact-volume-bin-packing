"""Exact checks of the published §8.2 regression, not a new counterexample.

Source: Yuan, Teng, and Sun, https://hexagonmath.org/pdf/2610.00395v1
"""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations

TYPES = [-34, -28, -20, 7, 10, 13, 14, 17, 21]
COUNTS = [2, 2, 2, 1, 3, 1, 3, 3, 1]
BASE = [a for a, n in zip(TYPES, COUNTS) for _ in range(n)]
SCORES = BASE + [100 * a for a in BASE]
PATTERNS = [
    (-20, 10, 10), (-20, 7, 13), (-28, 14, 14),
    (-28, 7, 21), (-34, 17, 17), (-34, 13, 21),
]
DOUBLE_WEIGHTS = [3, 1, 3, 1, 3, 1]
PACK_FIVE = [
    (-20, 10, 10), (-20, 7, 13), (-28, 14, 14),
    (-28, 10, 14), (-34, 17, 17),
]


def maximum_matching(n, triples):
    """Exact subset recurrence, branching on the first remaining label."""
    anchored = [[] for _ in range(n)]
    for i, j, k in triples:
        anchored[i].append((1 << i) | (1 << j) | (1 << k))

    @lru_cache(None)
    def visit(mask):
        if not mask:
            return 0
        low = mask & -mask
        i = low.bit_length() - 1
        return max(
            visit(mask ^ low),
            max((1 + visit(mask ^ t) for t in anchored[i] if mask & t == t), default=0),
        )

    return visit((1 << n) - 1)


def main():
    m = len(SCORES) // 3
    sizes = [Fraction(1, 3) + Fraction(a, 100000) for a in SCORES]
    assert m == 12 and sum(sizes) == m
    assert all(Fraction(1, 4) < s < Fraction(1, 2) for s in sizes)

    # Distribute each type-pattern's weight uniformly among its labelled
    # realizations to get an exact weight on every feasible item triple.
    for scale in (1, 100):
        items = [scale * a for a in BASE]
        records = Counter()
        for w2, pattern in zip(DOUBLE_WEIGHTS, PATTERNS):
            pattern = sorted(scale * a for a in pattern)
            labels = [
                t for t in combinations(range(len(items)), 3)
                if sorted(items[i] for i in t) == pattern
            ]
            assert labels and sum(pattern) == 0
            for t in labels:
                for i in t:
                    records[i] += Fraction(w2, 2 * len(labels))
        assert set(records) == set(range(len(items))) and set(records.values()) == {1}
        assert sum(DOUBLE_WEIGHTS) == 12  # LP weight 6 at this scale.

    triples = list(combinations(range(len(SCORES)), 3))
    zero = [t for t in triples if sum(SCORES[i] for i in t) == 0]
    nonpositive = [t for t in triples if sum(SCORES[i] for i in t) <= 0]
    assert len(zero) == 48 and len(nonpositive) == 3280
    assert all(t[0] // 18 == t[-1] // 18 for t in zero)
    zero_per_block = [t for t in zero if t[-1] < 18]
    nonpositive_per_block = [t for t in nonpositive if t[-1] < 18]
    assert maximum_matching(18, zero_per_block) == 4
    assert maximum_matching(18, nonpositive_per_block) == 5
    nu_zero = 2 * 4

    # Consume distinct physical items in the published 11-triple witness.
    witness = PACK_FIVE + [tuple(100 * a for a in t) for t in PACK_FIVE]
    witness += [(-3400, 1700, 21)]
    consumed = Counter(a for t in witness for a in t)
    assert consumed <= Counter(SCORES)
    assert all(sum(t) <= 0 for t in witness)
    assert len(witness) == 11  # A 12th triple would force all 12 to sum to zero.
    nu_nonpositive = len(witness)
    opt = m + (m - nu_nonpositive + 1) // 2
    wrong_opt = m + (m - nu_zero + 1) // 2
    assert (opt, wrong_opt) == (13, 14)
    print(f"Published control: LP={m}, OPT={opt}, nu_zero={nu_zero}, nu_nonpositive={nu_nonpositive}.")
    print(f"A zero-only checker would incorrectly report OPT={wrong_opt}.")


if __name__ == "__main__":
    main()
