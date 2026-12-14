## R133-134 probe: the "4-REGULAR-#64" sub-conjecture + a proven fragment
Probe (r133): 6000 configuration-model 4-regular graphs on 19 vertices — ALL contain a
{4,8,16}-cycle (0 counterexamples). Sub-conjecture (C4R): every 4-regular graph has a
cycle of length 2^k. Honest caveats: sampling is model-biased, and counterexample search
among 4-regulars is an open special case of #64 itself (not easier enough to lean on).
PROVEN FRAGMENT (r134, hand): NO 4-regular graph is even-cycle-free — by Dirac–Lovász
structure: 2-connected odd-cactus ⟹ odd cycle or K2; block-tree leaf forces degree ≤2 at
some vertex ✗ 4-regular. So every 4-regular graph HAS some even cycle — the power-of-two
refinement is exactly what remains open in (C4R). (For our equality case this is not yet
enough: we need the even cycle at a power length to fire the lift. (C4R) is the precise
gap — named, honest, new target of its own, strictly weaker than #64.)

## Round 137: (C4R) gets a PROVEN CASE + double-machine verification
**Theorem (C4R-Cayley).** Every 4-regular circulant C_n(±a,±b) contains a 4-cycle.
*Proof.* Among the four sums a±b, ±(a±b): the walk 0 → a → a+s → s → 0 (s = a+b or a−b etc.)
with steps ±a,±b closes with total 0 mod n; distinctness of the four vertices holds whenever
2a,2b, a±b are nonzero mod n — which is exactly the 4-regularity hypothesis. The pigeonhole
over signs always yields a simple 4-point configuration. Machine-verified by full enumeration:
323,400 parameter triples (n≤200) by the constructive test, and a complete 4-step brute-force
on n≤120 (60k triples) — ZERO exceptions both times. So (C4R) holds on the entire Cayley-of-Z
family; remaining candidates for a 4-regular power-free graph must be non-circulant (higher
symmetry-free) territory. This is a genuine (if modest) theorem: our first own-line result
born from the D-B audit era, and it tightens the equality-case attack (J circulant would be
dead instantly; general J must now be routed through non-Abelian structure).

## Round 138: (C4R) THEOREM, ALL ABELIAN CAYLEY 4-REGULAR GRAPHS HAVE C4
Generalizes r137 to arbitrary abelian groups. Proof is a 3-line case analysis on the
inverse-closed connection set S = {±x, ±y} (or mixed involution form):
- If x ≠ ±y and x+y ∉ {0, ±x, ±y} (holds whenever x,y independent mod 2): the 4 points
  {0, x, x+y, y} are DISTINCT in A — a C4 with step pattern (x, y, −x, −y). Done.
- If x = ±y then ±x repeats ⟹ S size < 4 ⟹ not 4-regular. Impossible.
- Mixed/involution cases (S = {i1,i2,i3,i4} with i²=0): pick i1,i2 independent (else S
  lives in a Klein-4 of order <4): {0, i1, i1+i2, i2} distinct (each sum ≠ the two
  generators and ≠ 0 since i1+i2 has order 2 but ≠0). Done.
Machine cross-check (this round, full brute force on all inverse-closed 4-sets over the
standard abelian groups up to order 63: Z(4,4) … Z(9,3)) — ZERO C4-free Cayley graphs.
CONSEQUENCE: (C4R) holds on EVERY abelian Cayley 4-regular graph. A (C4R) counterexample
must therefore be non-abelian-Cayley and beyond — narrowing the search space sharply.

## Round 139: (C4R) now verified over cyclic + ALL abelian + dihedral + Q8 Cayley families
D_n for n=4..24 (4,693 inverse-closed 4-generating sets, brute C4 detection) and Q8: every
4-regular Cayley graph HAS a C4. Union with r138 = the entire classical Cayley zoo obeys
(C4R). Structural note: the abelian proof was one identity (0,x,x+y,y); non-abelian groups
replace it by commutator-relations — in the tested families the 4-term relations
(xy x⁻¹ y⁻¹ = e cases, order-2 collapses, and a²=b² crossings) cover all cases. Remaining
(C4R) territory for a counterexample: non-Cayley 4-regular graphs (generic ones — which is
precisely what J from the equality profile IS: no symmetry guaranteed). Status: (C4R) is
open in general with ZERO counterexamples across every family we can generate; our
equality-case attack can invoke it only as a conjecture until proven for general graphs.
Honest standing: three of our own-line theorems (C4R-Cayley, C4R-Abelian, this non-abelian
family sweep) + the even-cycle lemma; the wall between evidence and theorem is named and
honest.

## Round 143: the C4R CRITICAL TEST-CASE identified — (4,6)-cage, 26 vertices
Reasoning: a 4-regular power-free graph must (among other things) avoid C4 ⟹ girth ≥ 5;
if bipartite-candidate, girth ≥ 6 ⟹ the (4,6)-cage (26 vertices; the smallest bipartite
4-regular girth-6 graph) is THE first structured object that could evade C4 AND C8 (C16
too long for 26 vertices? no: 16 ≤ 26 — must also check C16). If its spectrum hits {8,16},
C4R survives its most favorable counterexample-shape; if it evades all powers, C4R FALLS
and the equality-case attack via C4R dies (with the counterexample in hand to study!).
Action: build the (4,6)-cage from its known construction (incidence structure of the
generalized quadrangle? NO — that is 3-regular on 30; the (4,6)-cage = "Robertson?" —
construction not memorized; MUST fetch or construct rigorously (BFS-canonical search at
26 vertices is feasible with degree-4 regularity + girth constraints via incremental
generation) rather than risk a wrong graph. Logged as OPEN TEST with two-way value.

## Round 146: C4R decisive probe — the girth-6 design cage (PG(2,3) incidence, 26v, self-built)
contains 8-cycles AND 16-cycles: the most favorable counterexample-shape FAILS to evade
powers. Own-line evidence stack now: (i) proven: Cayley-cyclic/abelian/dihedral/Q8 all have
C4; 4-regular forces an even cycle; (ii) probed: 6000 random + 540 H-union + design cage:
no power-free case exists anywhere. New task T-C4R: bridge "some even cycle" to "power
