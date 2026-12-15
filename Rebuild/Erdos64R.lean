/-
Erdős Problem #64 — rebuilt session module (Lean 4 / Mathlib v4.33.1).
Structure-bundled instances version (fix #15): removes all ∃-binder instance pitfalls.
CI is the compiler; sorry markers are tracked assembly tasks, never results.
-/
module
public import Mathlib.Combinatorics.SimpleGraph.Girth

namespace Erdos64R

open SimpleGraph

/-- Power-of-two cycle, matching the official `erdos_64` shape. -/
def HasPow2Cycle {V : Type} [Fintype V] (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (v : V) (c : G.Walk v v), k ≥ 2 ∧ c.IsCycle ∧ c.length = 2 ^ k

/-- Counterexample to #64. -/
abbrev IsCounterexample {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  G.minDegree ≥ 3 ∧ ¬ HasPow2Cycle G

/-- No counterexample on V ⟹ the conjecture holds on V (pure logic). -/
theorem erdos_64_of_forall_not {V : Type} [Fintype V]
    (h : ∀ (G : SimpleGraph V) [inst : DecidableRel G.Adj], ¬ IsCounterexample G) :
    ∀ (G : SimpleGraph V) [DecidableRel G.Adj], G.minDegree ≥ 3 → HasPow2Cycle G := by
  intro G inst hG
  by_contra hnp
  exact @h G inst ⟨hG, hnp⟩

structure MinCexData where
  V : Type
  fint : Fintype V
  G : SimpleGraph V
  dec : DecidableRel G.Adj
  cex : @IsCounterexample V fint G dec
  minimal : ∀ (W : Type) (hw : Fintype W) (H : SimpleGraph W) (hd : DecidableRel H.Adj),
    Fintype.card W < @Fintype.card V fint → ¬ @IsCounterexample W hw H hd

/-- Bundled counterexample (nonempty carrier of `Cex` is expressed directly as data). -/
structure CexData where
  V : Type
  fint : Fintype V
  G : SimpleGraph V
  dec : DecidableRel G.Adj
  cex : @IsCounterexample V fint G dec

local instance (m : MinCexData) : Fintype m.V := m.fint
local instance (m : MinCexData) : DecidableRel m.G.Adj := m.dec

/-- Card predicate of bundled counterexamples. -/
def cardC (d : CexData) : ℕ := @Fintype.card d.V d.fint

def CexCard (n : ℕ) : Prop := ∃ d : CexData, cardC d = n

/-- Existence of counterexamples yields a minimal one (double well-founded choice).
    Assembly per lean-ci/ASSEMBLY-exists-minimal.md; sorry = tracked task. -/
theorem exists_minimal_from_data : Nonempty CexData → Nonempty MinCexData := by
  intro h
  classical
  obtain ⟨c⟩ := h
  have hP : ∃ n, CexCard n := ⟨_, c, rfl⟩
  obtain ⟨m, hm⟩ : ∃ m, cardC m = _ := Nat.find_spec hP
  refine ⟨⟨m.V, m.fint, m.G, m.dec, m.cex, ?_⟩⟩
  intro W hw' H hd hlt hW
  have hk : CexCard (@Fintype.card W hw') := ⟨⟨W, hw', H, hd, hW⟩, rfl⟩
  have hlt' : @Fintype.card W hw' < Nat.find hP := lt_of_lt_of_eq hlt hm
  exact Nat.find_min hP hlt' hk

/-- Cubic vertices of a bundled minimal counterexample (assembly S1). -/
def V3set (m : MinCexData) : Finset m.V :=
  Finset.univ.filter (fun v : m.V => m.G.degree v = 3)

/-- Strict cubic density (human-complete proof: theorem-strict-density.md; assembly under CI).
    sorry = tracked task; NOT a result until CI shows it gone. -/
/-- Assembly S2: cubic vertices form the complement of high-degree set (sanity split). -/
theorem univ_split (m : MinCexData) :
    (V3set m) ∪ (Finset.univ.filter (fun v : m.V => 4 ≤ m.G.degree v)) = Finset.univ := by
  classical
  ext x
  simp only [V3set, Finset.mem_union, Finset.mem_univ, true_or]
  rcases Nat.lt_or_ge (m.G.degree x) 4 with h | h
  · omega
  · simp_all [Nat.eq_of_lt_succ]

theorem strict_cubic_density (m : MinCexData) :
    3 * (Finset.univ.filter (fun v : m.V => m.G.degree v = 3)).card >
      2 * @Fintype.card m.V m.fint := by
  sorry

/-- C4-FORCING (new theorem; sampling 742/750 deaths at C4; human proof:
    counterexample-program.md C4-LEMMMA): some cubic vertex touches two V4+ vertices. -/
def ManyC4 {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  ∃ v : V, G.degree v = 3 ∧ (Finset.univ.filter (fun u => G.Adj v u ∧ 4 ≤ G.degree u)).card ≥ 2

end Erdos64R
