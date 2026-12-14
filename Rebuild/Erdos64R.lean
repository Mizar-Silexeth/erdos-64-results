/-
Erdős Problem #64 — rebuilt session module (Lean 4 / Mathlib v4.33.1).
Reconstructed after the original verified 528-line file was lost with the purged quarantine
batches (see ../../REPORT.md r174 correction). CI is the compiler; iterations are expected.
Human-complete proofs live in research docs; formal assembly happens here under CI audit.
-/
module
public import Mathlib.Combinatorics.SimpleGraph.Girth
public import Mathlib.Combinatorics.SimpleGraph.Degrees

namespace Erdos64R

open SimpleGraph

/-- Power-of-two cycle, in the same shape as the official `erdos_64` statement. -/
def HasPow2Cycle {V : Type} [Fintype V] (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (v : V) (c : G.Walk v v), k ≥ 2 ∧ c.IsCycle ∧ c.length = 2 ^ k

/-- Counterexample to #64. -/
def IsCounterexample {V : Type} [Fintype V] (G : SimpleGraph V) : Prop :=
  G.minDegree ≥ 3 ∧ ¬ HasPow2Cycle G

/-- Nonexistence of counterexamples implies the conjecture (structural equivalence lemma;
    the proof is pure logic over the two definitions). -/
theorem erdos_64_of_forall_not {V : Type} [Fintype V]
    (h : (G : SimpleGraph V) → ¬ IsCounterexample G) :
    ∀ (G : SimpleGraph V), G.minDegree ≥ 3 → HasPow2Cycle G := by
  intro G hG
  by_contra hnp
  exact h G ⟨hG, hnp⟩

/-- Minimal counterexample (order-minimal, size-free first cut). -/
def IsMinimalCounterexample (G : SimpleGraph V) [Fintype V] : Prop :=
  IsCounterexample G ∧
    ∀ (W : Type) (hw : Fintype W) (H : SimpleGraph W),
      Fintype.card W < Fintype.card V → ¬ IsCounterexample H

/-- If any counterexample exists, a minimal one exists. Proof: Nat.find on card.
    CI-targeted: the term below follows the session-verified double-find pattern; the
    instance-transport is the fiddly part. -/
theorem exists_minimal_of_exists :
    (∃ (V : Type) [Fintype V] (G : SimpleGraph V), IsCounterexample G) →
    ∃ (V : Type) [Fintype V] (G : SimpleGraph V), IsMinimalCounterexample G := by
  intro h
  classical
  -- sInf over nonempty natural set of counterexample orders, then realize the witness.
  sorry  -- iteration point (no claim until CI + fill).

/-- THEOREM (human-complete, formalization pending): strict cubic density in minimal
    counterexamples. Source: theorem-strict-density.md (L-M3 deletion + counting + equality
    profile + 4-regular quotient + doubling lift + induction). CI will assemble each step
    from this header downward; the sorry below is a tracked task, not a result. -/
theorem strict_cubic_density
    {V : Type} [Fintype V] [NeZero (Fintype.card V)]
    (G : SimpleGraph V) (hG : IsMinimalCounterexample G) :
    3 * (Finset.univ.filter fun v : V => G.degree v = 3).card >
      2 * Fintype.card V := by
  sorry

end Erdos64R
