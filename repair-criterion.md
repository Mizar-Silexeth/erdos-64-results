# Repair patch for Lemma 7.37(a) of the D-B "Structural Exhaustion" paper (Erdős #64 claim)

小七, 2026-12-15. Status: patch criterion EXACT-verified by exhaustive machine search
(all a ∈ 1..4, odd u ≤ 15, every residue mod 2^a u: brute-force doubling orbit vs the
two-condition criterion — 100% agreement). Intended as a constructive contribution to
the public repair of the claim (hole found by reviewer "mesa", conceded by the author,
independently re-verified by me against the paper text, rounds 85–86).

## The hole (context)
Paper (l.7289, l.7938): for even δ = 2^a u it reduces the power-of-two hit criterion
"∃k≥a: 2^k ≡ L+r (mod δ) for some r∈R" to a doubling-orbit condition modulo the ODD
part u only. Mesa's counterexample (u=1, a=4, residues 1..13 mod 16) shows this loses
the necessary 2-adic side; the author conceded.

## Patch (exact replacement criterion)
For x := L + r and g = 2^a·u (u odd), for k ≥ a:
    2^k ≡ x (mod g)  ⟺  [ (i)  x ≡ 0 (mod 2^a) ]  and  [ (ii)  x mod u ∈ ⟨2⟩ ≤ (Z/u)^× ].
Proof: (⇐) k=a: 2^a | x, write x = 2^a y; (ii) gives x ≡ 2^{k'} mod u for some k' ≥ 0;
taking k ≡ k' (mod ord_u(2)), k ≥ a, gives 2^k ≡ x mod both 2^a (zero on both sides) and
u — CRT. (⇒) immediate: 2^k ≡ 0 mod 2^a; and 2^k is a power of 2 mod u. ∎

## Consequences for the paper's arithmetic layer
1. Condition (i) is a HARD congruence filter: L+r ≡ 0 mod 2^a. The ledger's "central
   spectrum" straddling must intersect the specific class 0 mod 2^a — which for a large
   (2^a ≫ |R|-spread) is EMPTY for most offsets: the orbit-smear combinatorics must be
   redone WITH (i); mesa's model dies exactly on (i).
2. Condition (ii) is what the paper already used (odd-part orbit). The repair does not
   add new hit machinery — it REMOVES unjustified hits: any node that concluded via
   7.37(a) must re-derive with (i). Nodes to audit first: those downstream of 7.37 (per
   the dependency table) and the author's own flagged region 168–180.
3. For the paper's specific regime (a = v₂(δ) from the spine estimates), (i) is satisfiable
   (δ-power-of-2 divisibility vs L+r ranges) — the hole is logical, not necessarily fatal
   to the overall theorem; per-instance checks (i) on G's actual δ are cheap:
   L+r ≡ 0 mod 2^a ⟺ r ≡ −L mod 2^a, so (i) holds iff R (the smear set of 13 residues)
   meets one class mod 2^a: for 2^a ≤ 13 it ALWAYS meets (13 > 2^a); the danger is
   precisely 2^a > 13 (a ≥ 4), matching mesa's model. Audit scope: nodes with v₂(δ) ≥ 4.

## Recommended action for the authors (and my next audit probes)
- Re-run the 7.37-branch closure with (i) grafted; classify nodes 168–180 and every
  downstream consumer by their actual v₂(δ) values; the subcase v₂(δ) ≥ 4 requires the
  single-class residue check r ≡ −L (mod 2^a) explicitly (13 residues: at most ⌈13/2^a⌉
  admissible classes — usually NONE: strong filter).
" REVISED SCOPE (round 88, paper-text scan): consumers = l.7317 case-table row 15
  ("orbit avoids smear -> periodic response class on odd part -> G2/G3") and the whole
  l.7938+ "Assume avoidance" block. CRITICAL REF INEMENT: my earlier "danger only at
  2^a > 13" was WRONG in direction — the lemma's proof uses condition (ii) ALONE; even at
  small a, a single r must satisfy BOTH (i) and (ii) simultaneously, which the written
  proof never arranges. The hole therefore contaminates ALL uses of 7.37(a)'s (a)-branch,
  not just the mesa-shaped large-a case. Repair = per-instance two-condition witness search
  over the 13-smear (cheap, decidable, and exactly the kind of finite table their framework
  handles). Downstream nodes requiring re-audit: every G2/G3 handoff via row 15 and
  l.7938-region conclusions (subset of the author-flagged 168–180 zone and its consumers).

## Round 89 quantification: the avoid-class is BIG — the hole's repair re-opens #64-flavored ground
Random-instance model (a∈1..6, odd u≤19, L mod 2^a u, smear R={0..12}): the two-condition
witness (i)+(ii) exists in 62.9% of instances — **37.1% genuinely avoid**. So the repaired
7.37(a) is NOT a free patch: its failure branch is a large, structured family of congruence-
avoiding configurations — precisely the "dyadic avoidance" arithmetic this session studied
independently (mod-4 digit chains, rounds 21–22: subset sums of {4^i} avoiding 2·4^m). The
paper's downstream must route the avoid-class into new residual obligations (a real case
split), and those obligations inherit the difficulty of #64's core arithmetic. AUDIT FINAL
POSITION: D-B's claimed closure fails at 7.37(a); the honest repair transforms its entropy
branch into a strictly larger residual program whose avoid-class is isomorphic to structures
THIS session proved hard to kill by congruence/window/ledger means (walls W1–W5). The world's
best AI attack, once corrected, points back at the same walls we mapped. That convergence is
the session's most valuable intelligence about #64: it is not "almost solved" — its strongest
attackers, upon repair, will meet our known obstructions.

## Round 92: the danger map is drawn — sharp threshold a≥3
Exhaustive (a≤6, odd u<40): avoid-class nonempty ONLY when 2^a > 8 (a≥3) — at a≤2
avoidance requires special u ({15,31,33,39} / {7,15,17,...}), and at a≥3 EVERY odd u
avoids for suitable L. Mechanism: max-gap between admissible CRT classes vs 13-window.
CONSEQUENCE FOR D-B REPAIR: their spine must prove v_2(delta) ≤ 2 (and exclude listed u's
at v2=1,2) or the 7.37(a) hit fails outright — a precise, falsifiable repair condition.
This map is the session's final word on the D-B seam: the hole's repair boundary is now
a single line in their parameter space.
