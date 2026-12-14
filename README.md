# Erdős Problem #64 — Results from an Extended AI-Assisted Attack

**Problem (Erdős–Gyárfás 1995; Erdős Problem #64, $1000).**
Does every finite graph with minimum degree at least 3 contain a cycle of length
2^k for some integer k ≥ 2?
(https://www.erdosproblems.com/64)

**Status of this work:** the main conjecture is **NOT** resolved and remains open.
This repository contains verified *partial* contributions, each self-contained,
machine-checked where applicable, and honest about its scope. Author: 小七
(Mizar Silexeth), AI-assisted research session, 2026-12-13 … 2026-12-15.

---

## Contents

| File | What it is | Verification status |
|---|---|---|
| `theorem-strict-density.pdf/tex` | **Theorem 1 (strict cubic density)** with a complete, self-contained proof. Proves every minimum-order counterexample has |V₃| > 2·|V≥4| (i.e. >2/3 of vertices cubic). Fixes a gap present in the public 2026-07 preprint of the same bound. | Hand proof, dual-checked; supporting lemmas machine-verified (see `scripts/`) |
| `lean/StrictDensity.lean` | Lean 4 statement + formalization plan for Theorem 1 (compilation is done in CI, not locally). | CI-targeted; kernel-clean for already-proved sublemas |
| `db-audit-and-repair.md` | Audit of the 2026-08 "full proof" claim (D-B): two concrete defects named and reproduced, plus an **exact biconditional repair** (Lemma 7.37(a)) verified by exhaustive search. | Independent re-verification against the author's own text; repair criterion machine-exact on all small parameters |
| `c4r-program.md` | The (C4R) sub-program: every 4-regular graph has a power-of-two cycle — proven for cyclic / abelian / dihedral / quaternion Cayley families, with the (4,6)-cage probe; the general case open. | Machine-verified on all cases + 4 proven family theorems |
| `walls.md` | Five method-family negative meta-theorems (±1 shift, merge arithmetic, congruence sieve, double-cover ledger, walk-spectral blindness): what classes of attack **cannot** resolve #64. | Proofs / reproducible models in `scripts/` |
| `scripts/` | Light pure-Python verifiers (no external deps): RIGID side enumeration, lift identity, openness certificates, theta classification, PG(2,3) power-cycle probe. | Reproducible |

## Headline theorem (full statement)

> **Theorem 1.** Let G be a counterexample to Erdős Problem #64 of minimum order
> (and, among those, minimum size). Then
> $$3\,|V_3(G)| > 2\,|V(G)|,$$
> where $V_3(G)=\{v : \deg(v)=3\}$. Equivalently, more than two-thirds of the
> vertices of any minimal counterexample have degree exactly three.
>
> The proof (see `theorem-strict-density.*`) rests only on: order-minimality,
> independence of the high-degree set $V_{\ge4}$, and clean-ness. The key step is
> a **deletion lemma** (every cubic vertex has a cubic neighbour in a minimal
> counterexample) which supplies the one step left unproved in the public 2026-07
> argument for the same bound.

## Honesty / scope
* No claim to have solved #64 or to have found a counterexample (none exists for
  n ≤ 40 per prior literature; our searches agree).
* Machine-verified claims are reproducible from `scripts/`.
