# Unbounded additive gaps in exact-volume three-item bin packing

## Statement

For every integer d ≥ 0, there are 3m labelled rational scores of sum zero for which the zero-sum triples have a fractional perfect matching, yet every matching of nonpositive-sum triples has fewer than m−d members. Taking d=2 refutes Conjecture 9.1 of Yuan, Teng and Sun. The construction certifies its fractional perfect matching by a list of triples in which each label occurs exactly twice.

Equivalently, for every c ≥ 0 there are 3m items with sizes strictly between 1/4 and 1/2 and total size m. The configuration LP has optimum m, while no integral packing into m+c bins exists. For the implication use d=2c. Every bin holds at most three items, and a packing into m+c bins would have to contain at least m−2c triples. Centering their sizes at 1/3 turns those triples into a matching of nonpositive score. The scaling from scores can be arbitrarily small.

## Proof

**1. Start with a doubled fractional packing.** The OpenAI five-item construction supplies, for any c, a rational instance on 5B items of size greater than 1/6 with integral optimum greater than B+c. Its explicit fractional templates have the following stronger realization. There are 2B feasible rows and every labelled item occurs exactly twice across the rows. To see this, the multiplicity of each global or flag species in the templates is twice the number of its physical copies. Assign its template occurrences bijectively to the physical copies crossed with a two-element set. The remaining physical items already have multiplicity two in the template rows. The extraction uses the upstream K₄ soundness and inventory lemmas.

**2. Fill every row exactly.** Write s for the unused capacity of one row. Create four private pairs of tokens of size s/8. Put all eight tokens in the row. For each pair, introduce one ballast item of size 1−s/8 and two new rows, each containing the ballast and one of the two tokens. Every augmented row has load one and every augmented item still occurs twice. There are 8B ballast items. Each is at least 7/8, so it cannot share a bin with another ballast or with any original item. Deleting their bins recovers an original packing from every augmented packing. There are 29B augmented labels and 18B rows, hence a fractional budget B′=9B. Zero-size tokens cause no difficulty.

**3. Encode rows by triples.** For each row make a private vertex for each prefix, including the empty and complete prefixes. Its height h is the prefix load, so it lies in [0,1]. There are N=2(29B+B′)=76B vertices. Make three classes, each with N labels. The first two are left and right copies of the vertices. The third has an active label for every augmented item, one reset per pair of rows, and N/2 filler labels. Give the labels the respective scores

    L(u) = −30 + h(u)
    R(v) =  10 − h(v)
    J(j) =  20 + a(j)

Here a(j) is the item size, −1 for a reset, or zero for a filler. For each step u→v of a row, use the triple (L(u),R(v),J(item)). Close each row with a reset step from height one to zero. Every such triple has sum zero. Each left and right label now occurs once and each active job and reset occurs twice. Add a self-loop at each vertex, assigning one filler label to each pair of loops. All labels now occur twice. Giving weight 1/2 to each indexed triple and aggregating equal triples gives the requisite fractional perfect matching. Summing its equalities also gives total score zero.

**4. Extract paths from a large matching.** Suppose a matching has at least N−d nonpositive triples. At most 3d labels are uncovered. Assign type values −3, 1, 2 to the three classes. Their global sum is zero. The score of a label differs from ten times its type by at most one, so every matched triple has nonpositive integer type sum. Each uncovered label has type at most two. Consequently at most 6d matched triples have negative type sum. The only zero-type multiset of three labels uses one label of each class. Keep those triples, and let D be their count shortfall from N. Then D≤7d.

Remove the reset triples from the retained set. Each other triple represents an arc u→v of nonnegative length a with h(u)+a≤h(v). The sources are distinct and the destinations are distinct. If there are e remaining arcs, at most N−e of their positive intervals [h(u),h(u)+a) can cover any one point. Indeed, write S for the set of vertices at or below that point. Every arc ending in S must start in S. At most N−e vertices anywhere lack an incoming arc. Subtract the number of arcs ending in S from those starting in S to bound the outgoing crossings.

Color the positive intervals by increasing left endpoint, reusing a color whenever its previous interval has ended. At most N−e colors suffice, and each color has total length at most one. Since at most B′ reset triples were removed, N−e≤D+B′. There are at most D omitted positive jobs because the retained triples have distinct job labels. Give each omitted positive job its own bin. This places the positive augmented items in B′+2D bins. Zero-size tokens can be placed anywhere when a bin exists.

**5. Decode the contradiction.** Removing the 8B private ballast bins leaves an original packing in at most B+2D≤B+14d bins. Choose the original instance with gap greater than 14d to obtain a contradiction. No search over an astronomically large K₄ parameter instance is required. The resulting certificate is a general existence proof in the Lean kernel.

## Sources and scope

The named statement is the October 2026 preprint's Conjecture 9.1, p. 15. Its Theorem 1.1 and Corollary 1.2 treat bounded pattern dimension; its examples with an unbounded shortfall of **zero-sum** triples achieve additive bin gap one. The integral packing question permits all **nonpositive** triples. Our proof controls them all. [Yuan, Teng and Sun](https://hexagonmath.org/pdf/2610.00395v1)

The source five-item gap and template inventory come from OpenAI, September 24, 2026. The end-to-end proof imports 44 modules from that development. [Pinned source](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Computability/BinPacking) · [Formal scope](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/118.md)

The reduction to triples via load states is indebted to Doron-Arad, November 6, 2026. His Lemma 2.1 encodes partial loads and recovers source packings from near-optimal three-item packings. His unconditional gap construction achieves LP=m. The load scores sum to source volume minus the bin budget. The K₄ specialization has strictly negative total load score, as computed in the accompanying volume audit. The private ballast construction makes the signed-score sum exactly zero while preserving the integral obstruction. The kernel proof uses its own three-class cycle encoding and interval decoder. [Doron-Arad, §§2 and 4](https://arxiv.org/html/2611.09447v1)

No equal earlier result was located in the dated public search. General MIRUP disproofs, numerical 3-dimensional matching NP-hardness, finite-dimensional additive-one results, and lower bounds on rounding algorithms do not by their stated conclusions supply this exact-volume gap. The unrestricted asymptotic order of the configuration-LP gap and a small explicit counterexample remain open in this work. The verified existence result has no algorithm-performance or practical-speedup claim.
