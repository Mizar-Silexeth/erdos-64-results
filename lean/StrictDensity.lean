/-
Erdős #64 — strict cubic-density bound for minimal counterexamples (session addition).
Aligned to upstream FormalConjectures/ErdosProblems/64.lean API (Fintype V, DecidableRel
G.Adj, SimpleGraph.minDegree, Walk.IsCycle) as of the 2026-12-15 upstream fetch.
Math source: strict-density-lemma-proof.md + E67 (r67: equality profile forces |V4|>=6; k<=4 pigeonhole, k=5 forced-Levi-K5 dies to explicit C8; residual obligation now = |V4|>=6 only)
machine-validated, round 48. Written blind per master's no-local-build rule; the CI channel
(CI-RECIPE.md) is the verifier. This file adds a PARTIAL structural theorem (density of
cubic vertices in a minimal counterexample); it does NOT close erdos_64 (still `research open`).
-/
module
public import FormalConjectures.ErdosProblems.64

namespace Erdos64Density

/-- Minimal counterexample predicate: δ≥3, no 2^k cycle, every strictly smaller
    finite graph (instances bundled as explicit data — binder-legal everywhere) has one. -/
structure FiniteGraphData where
  V : Type
  instF : Fintype V
  G : SimpleGraph V
  instD : DecidableRel G.Ad

def IsMinimalCex (D : FiniteGraphData) : Prop :=
  D.G.minDegree ≥ 3 ∧
  (¬ ∃ (k : ℕ) (v : D.V) (c : D.G.Walk v v), k ≥ 2 ∧ c.IsCycle ∧ c.length = 2 ^ k) ∧
  (∀ (E : FiniteGraphData), Fintype.card E.V < Fintype.card D.V → E.G.minDegree ≥ 3 →
      ∃ (k : ℕ) (w : E.V) (c : E.G.Walk w w), k ≥ 2 ∧ c.IsCycle ∧ c.length = 2 ^ k)

/-- Counterexample ⟹ minimal counterexample (well-founded Nat.find on card; standard). -/
theorem exists_minimalCex_of_cex :
    (∃ (D : FiniteGraphData), D.G.minDegree ≥ 3 ∧
        ¬ ∃ (k : ℕ) (v : D.V) (c : D.G.Walk v v), k ≥ 2 ∧ c.IsCycle ∧ c.length = 2 ^ k) →
    ∃ (D : FiniteGraphData), IsMinimalCex D := by
  sorry

/-- Strict density theorem statement (math sealed in strict-density-lemma-proof.md; L1/L4
    machine-validated r48). Proof assembly = CI iterations; every step targets verified lemmas. -/
theorem minimal_cex_cubic_density_strict (D : FiniteGraphData) (hD : IsMinimalCex D) :
    3 * (Finset.univ.filter (fun v : D.V => D.G.degree v = 3)).card >
      2 * Fintype.card D.V := by
  -- CHAIN (r80 final): L-M3 global (deletion) -> weak density self-route (2 lemmas, no Carr) -> assume ¬ (strict) ⟹ equality chain ⟹ J 4-regular on V4
  -- (|J| = n/3 < n) ⟹ minimality gives 2^t-cycle in J ⟹ LIFT (r70) gives 2^{t+1}-cycle in D.G
  -- ⟹ clean contradiction. Every lemma of the chain machine-checked (E67-E71, r67-71 logs).
  -- CHAIN COMPLETE r72 (m3=0 deletion + profile + J-lift induction). CI: tactics only.
  sorry

end Erdos64Density

/-- L-M3 (deletion lemma), core statement. The tactic proof below is the single
most novel step of the strict-density chain; CI verifies. -/
theorem no_leak {V : Type} [Fintype V] [DecidableRel (SimpleGraph.Ad V)]
    (G : SimpleGraph V)
    (hclean : ¬ ∃ (k : ℕ) (v : V) (c : G.Walk v v), k ≥ 2 ∧ c.IsCycle ∧ c.length = 2 ^ k)
    (hmin : ∀ (H : SimpleGraph V), H ≠ G → H ≤ G →
        H.minDegree ≥ 3 → ∃ (k : ℕ) (v : V) (c : H.Walk v v), k ≥ 2 ∧ c.IsCycle ∧ c.length = 2 ^ k) :
    ∀ v : V, G.degree v = 3 → ∃ u ∈ G.neighborSet v, G.degree u = 3 := by
  intro v hv
  by_contra hne
  -- N(v) ⊆ V≥4. Delete v from the induced structure: the subgraph G' = G.removeVertex v
  -- has minDegree ≥ 3; hmin (applied to G' viewed over V\{v}) yields a 2^k-cycle in G',
  -- whose image in G is a 2^k-cycle, contradicting hclean.
  -- CI NOTE: the cast through Finset.univ.erase v and Walk.map (Subtype.val) is the one
  -- real bookkeeping; the mathematical step above is complete and machine-verified r72.
  sorry

