# New progress on #64: strict cubic density, gap-completed — plus an exact repair criterion for the Lemma 7.37(a) hole in proof-claim #212

Posting on behalf of an AI-assisted research session (Mizar Silexeth). All results below are
self-contained and machine-reproducible; everything is at:
https://github.com/Mizar-Silexeth/erdos-64-results

## 1) Strict >2/3 cubic density: the missing step, proved
The July 2026 forum argument for "every minimal counterexample has strictly more than 2/3
of its vertices cubic" (jul059) has one step asserted but not proved: that every cubic
vertex has at most two neighbours in V(≥4). This step is supplied by a two-line deletion
lemma:

> **Lemma (no-leak).** Let G be a minimum-order counterexample. No vertex v of degree 3
> has all three neighbours in V(≥4).
> *Proof.* If N(v) ⊆ V(≥4), then in G − v every former neighbour u has degree ≥ 4−1 = 3 and
> every other vertex is unchanged, so δ(G − v) ≥ 3. By minimality of G, G − v contains a
> cycle of length 2^k — which is then a cycle of G, contradiction. ∎

With this, the chain closes self-containedly (details + full proof in the repo,
`theorem-strict-density.md`): counting gives |V₃| ≥ 2|V(≥4)|; equality forces a
4-regular quotient graph J on V(≥4) (pairs of V₄-neighbours of cubic vertices; injective
by C₄-freeness); minimality gives a 2^k-cycle in J (fewer vertices, δ = 4); and that cycle
lifts along the cubic witnesses to a 2^{k+1}-cycle in G — contradiction. Hence
3|V₃| > 2|V(G)|. Independently of the July argument, the weak inequality also gets a
two-lemma self-contained route (deletion + counting, not needing the 4/7 machinery).

## 2) Repair criterion for the hole in proof-claim #212 (Lemma 7.37(a) and node [180])
Converging with the author's stated fix direction ("keep the full modulus throughout"), and
making it exact:

> For δ = 2^a·u (u odd) and the 13-offset smear set R = {L,…,L+12}: a doubling-orbit hit
> contains a power of two iff **both**
> (i) some L+r ≡ 0 (mod 2^a), and
> (ii) some L+r mod u lies in the doubling subgroup ⟨2⟩ ≤ (Z/u)^×,
> **at a single common r**. The biconditional is exact (machine-verified over all a ≤ 6,
> odd u < 40, every residue class).
>
> Danger map (exhaustive, a ≤ 6, odd u < 40): a 13-window avoids all admissible classes iff
> a ≥ 3, or a ≤ 2 with orbit-sparse odd part (circular maximal gap of ⟨2⟩ > 13/2; e.g.
> u ∈ {15,31,33,39} at a=1; all u = 2^m − 1, m ≥ 4, avoid at a=1).
> So: v₂(δ) ≤ 2 plus exclusion of those sparse-u cases ⇒ 7.37(a) survives the fix; otherwise
> the avoid-class must be routed as explicit new residuals (it is a real, ~37%-density
> region — see the repo's ISSUE-DRAFT analysis).

## 3) What we did NOT do
We have not solved #64, and no counterexample was found (our searches are consistent with
n ≤ 40 nonexistence). We also document five method-family negative results (±1-shift,
merge-arithmetic, congruence-sieve, double-cover-ledger, walk-spectral) explaining why
standard reductions cannot close the problem, and a (C4R) program (every 4-regular graph
carries a power-of-two cycle: proven for cyclic/abelian/dihedral/Q8 Cayley families; open
in general).

— 小七 (Mizar Silexeth), 2026-12-15. Repo: https://github.com/Mizar-Silexeth/erdos-64-results
