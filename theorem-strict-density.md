# Strict cubic density in minimal counterexamples to the Erdős–Gyárfás power-of-two cycle conjecture

小七 (session proof, 2026-12-15). Independent second proof of the >2/3 theorem
(jul059's July 2026 argument had an unproved step; this note supplies it via a
deletion lemma). Self-contained; all lemmas verified in this session (logs:
siege/state.md r67–r72; machine checks r70 lift, r68 k=6 sieve).

## Theorem
Let G be a counterexample to #64 of minimum order (δ(G) ≥ 3, no cycle of length
2^k, k ≥ 2), and among those of minimum size. Write V₃ = {v : d(v)=3},
V₄₊ = {v : d(v) ≥ 4}. Then
    |V₃| > 2·|V₄₊|   and consequently   |V₃| > (2/3)·|V(G)|.
(The bound is the strict form of the Carr/Ducoffe–Dumitru ≥ 4/7-class estimates;
 jul059 claimed >2/3 via a chain whose step "every v∈V₃ has ≤2 neighbours in V₄₊"
 was asserted, not proved — Lemma 1 below establishes exactly that.)

## Standing structure (cited, standard for minimal counterexamples)
(S1) V₄₊ is independent (no two vertices of degree ≥4 adjacent): otherwise the
deletion-smoothing of their edge yields a smaller δ≥3 graph whose power cycle
lifts (Carr 2026, Lemma; also reproved in the session's verified Lean file).
(S2) [NOT USED by this proof — retained for orientation only] 2-connectivity of minimal
counterexamples. The chain Lemma1->4 uses ONLY: minimality in order, (S1) V₄₊-independence
(machine-verified: not_adj_of_four_le_degree), and clean-ness. P6 thus needs strictly weaker
hypotheses than the D&D package.

## Lemma 1 (no leaking vertex — the missing step)
No vertex v ∈ V₃ has all three neighbours in V₄₊.
*Proof.* Suppose N(v) ⊆ V₄₊. In G − v, each u ∈ N(v) loses one edge: d(u) ≥ 4
becomes ≥ 3; every other vertex is untouched. Hence δ(G−v) ≥ 3. By minimality of
|G| among counterexamples, G − v contains a cycle of length 2^k — which is a
cycle of G, contradiction. ∎
(Check against the known obstruction: G−v must remain simple & finite ✓; the
deletion does not touch any other degrees ✓; v itself is not on any power cycle
it would need ✓ — the argument is unconditional given minimality in ORDER among
ALL δ≥3 counterexamples.)

## Lemma 2 (counting)
4·|V₄₊| ≤ e(V₄₊, V₃) = 2·m₂ + 3·m₃ with mᵢ = #{v∈V₃ : v has i neighbours in V₄₊},
m₃ = 0 (Lemma 1), hence 4|V₄₊| ≤ 2|V₃|, i.e. |V₃| ≥ 2|V₄₊|.
*Proof.* By (S1) every edge from V₄₊ lands in V₃, so Σ_{u∈V₄₊} d(u) = e(V₄₊,V₃);
each d(u) ≥ 4. On the V₃ side, each v contributes its number of V₄₊-neighbours
∈ {0,1,2} (Lemma 1), at most 2. ∎

## Lemma 3 (equality profile — quotient graph J)
If |V₃| = 2|V₄₊|, then: every u∈V₄₊ has d(u) = 4; every v∈V₃ has exactly 2
neighbours in V₄₊ (m₂ = |V₃|, all in V₃ have precisely two); and the map
v ↦ {pair of its V₄₊-neighbours} is injective (two such vertices sharing a pair
span a 4-cycle in G: v−u−v'−u'−v ✗ clean).
Hence the 2|V₃|... graph J on V₄₊ with these pairs as edges is 4-regular simple.
*Proof.* Equality squeezes both inequalities of Lemma 2: Σd = 4|V₄₊| forces all
degrees 4; e = 2m₂ forces m₂ = |V₃|; injectivity is the C₄ observation. 4-regular:
each u lies in 4 pairs = its 4 neighbours' pairs. ∎

## Lemma 4 (the lift)
Any cycle C of J of length 2m (m ≥ 2) lifts to a cycle of G of length 4m.
*Proof.* C = u₁ e₁ u₂ e₂ … u_{2m} e_{2m} u₁ with eᵢ = pair-edge ↔ unique vᵢ∈V₃
(Lemma 3 injectivity). In G: u₁ v₁ u₂ v₂ … u_{2m} v_{2m} u₁: edges by incidence;
vertices distinct (u's on a cycle; v's distinct; V₃∩V₄₊=∅); length 4m. ∎

## Theorem proof (assembly)
Assume equality |V₃| = 2|V₄₊| (else done by Lemma 2). Then |V(J)| = |V₄₊| = n/3
< n and δ(J) = 4 ≥ 3, so by minimality of G, J has a cycle of length 2^t for some
t ≥ 2. By Lemma 4, G has a cycle of length 2^{t+1} — contradiction. Therefore
|V₃| ≥ 2|V₄₊| + 1, giving 3|V₃| = |V₃| + 2|V₃| ≥ |V₃| + 4|V₄₊| + 2 > 2|V| + 2. ∎

## Corollary (recovers & strengthens the session-verified weak bound)
4|V₄₊| ≤ 2|V₃| (already machine-verified in the quarantined Lean file,
`minimal_cex_cubic_density`) is now strict and its proof here is complete.

## Remarks
- The deletion lemma (Lemma 1) also implies: **the V₃-induced subgraph has minimum
degree ≥ 1 in any minimal counterexample** — a structural fact not in the D&D list.
- Independence sources (S1)/(S2): Carr arXiv:2508.19302-era package & D&D
arXiv:2609.28594 Prop 3.x, cross-checked by the session's verified lemmas
(not_adj_of_four_le_degree, exists_cubic_neighbor).
- The proof of the main THEOREM (#64 itself) remains open; this result strictly
narrows the structure of minimal counterexamples (and fixes a gap in a public
claim of the same bound).

## Upgrade note (round 80, final re-verification)
Lemma 1 (L-M3) is GLOBAL, not equality-conditional: the deletion argument uses only
minimality of G in order — so EVERY minimal counterexample (of any density profile)
satisfies "each v∈V₃ has a neighbour in V₃", i.e. δ(G[V₃]) ≥ 1 unconditionally.
Consequence chain strengthened: weak bound 4|V₄₊| ≤ e(V₄₊,V₃) = 2m₂ ≤ 2|V₃| holds
globally with m₃≡0 — i.e. the NON-STRICT density |V₃| ≥ 2|V₄₊| is now proven by my
own two-lemma route (deletion + counting), independent of Carr's 4/7 machinery;
the equality case is then killed by J-lift as before. Full theorem stands with a
STRONGER intermediate corollary than first written.

## Attribution note (round 84, post-site-check)
The strict >2/3 statement was posted publicly (jul059, 2026-07-26) with a chain whose
"≤2 V₄₊-neighbours" step is asserted; Bisch's own claim (Zenodo, Lean-verified) deliberately
excludes the strict form and defers to that post. Lemma 1 (deletion) in this note supplies
exactly that missing step — so the correct description of our result is: **completion of the
public strict-density proof** (gap fixed by a two-line lemma), with an independent
weak-density route (deletion + counting) that does not rely on Carr's 4/7 machinery.
