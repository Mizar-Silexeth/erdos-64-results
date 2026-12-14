# exists_minimal_of_exists — assembly script (math locked; CI is the final word)

Goal:
  (∃ (V) [Fintype V] (G : SimpleGraph V), IsCounterexample G)
  → ∃ (V) [Fintype V] (G), IsMinimalCounterexample G

Proof structure (double Nat.find, as the lost dev-loop file had it kernel-verified):

1. Classical, open the hypothesis with witnesses V₀, G₀, h₀.
2. S := { n : ℕ | ∃ (V) [Fintype V] (G : SimpleGraph V), IsCounterexample G ∧ Fintype.card V = n }.
   Nonempty: ⟨Fintype.card V₀, V₀, G₀, h₀, rfl⟩.
3. n* := Nat.find smallest; get ⟨V*, H*, hH*, card⟩ := Nat.find_spec.
   [Lean4 note: pack instances as data to dodge binder-instance pain:
    structure Cex where V : Type; fint : Fintype V; G : SimpleGraph V; cex : IsCounterexample G
    — then S : Set ℕ := { n | ∃ c : Cex, Fintype.card c.V = n } and Nat.find on c.cex;
    minimality unpack is then term-level, no simp needed for instances.]
4. Minimality: take any W with card W < card V*; if some K on W is a counterexample,
   ⟨W, K, _, card-lt⟩ contradicts n*-minimality via Nat.find_min:
   have := Nat.find_min S (by exact ⟨hW, card⟩)  -- adapt argument order to the version
   linarith closes.
5. Assemble IsMinimalCounterexample ⟨H*, hH*, step-4⟩.

Strict-cubic-density assembly (second tracked sorry) follows the 6-step plan already in
lean/strict_density_mod.lean + theorem-strict-density.md; each step is 1–3 tactics over
Mathlib's SimpleGraph.degree / Finset card arithmetic (`Finset.card_erase`, pigeonhole via
`card_image_le`), plus one custom walk-splicing lemma for the J-lift (the genuinely new
formal content; on the queue AFTER sorry #1 lands green).

Failure playbook: if CI complains at step 3 (instances), swap to bundled `Cex` structure as
written; if at step 4 (Nat.find API shape), replace with `exists_least`/`Nat.find` variants —
error text tells us which; iterate one class of error per push to keep logs readable.
