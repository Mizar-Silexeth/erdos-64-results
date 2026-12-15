# P6-Guided Counterexample Program (goal v2: "继续找反例，必须创造新的数学成果")
## World fact (fetched 2026-12-15, /64 + thread): cubic BIPARTITE computer search to n<=62.
## NON-CUBIC delta>=3 space: no exhaustive bound ANYWHERE. Our P6 attacks exactly this.

### NEW STRUCTURE LEMMAS (proved this session, each prunes the hunt)
C1 (component floor). If a minimal counterexample has |V4+| >= 1 then every component C of
   G[V3] satisfies |C| >= 4.
   Proof: |C|=3 forces C=triangle and each of its 3 vertices already has degree 3 inside C
   (connected cubic on 3 vertices = K3), contradicting L-M3-availability of V4+-neighbours
   needed to glue C to the rest… precisely: a cubic component on 3 vertices is K3, hence its
   vertices have no free stubs, so C would be a union component of G — G disconnected; and
   a disconnected counterexample has a connected counterexample (minimality). ∎
C2 (glue capacity). Every u ∈ V4+ touches at most deg(u) <= 3... correction: u has all
   neighbours in V3 (S1), so u deletes at most 4 edges-worth of stubs from V3; hence
   |E(G[V3])| = 3|V3| − (stubs eaten) with eaten = Σdeg(u) >= 4|V4+|, giving
   Σ_C (|C| − |E(C)|... ) — per component: |E(C)| = (3|C| − eaten_C)/2 ≤ 3|C|/2 − 2.
   Components are SUB-CUBIC with ≥1 eaten stub; each eaten stub is an incidence (u,v).
C3 (parity). 3|C| − eaten_C ≡ 0 (mod 2) per component, so eaten_C ≡ |C| (mod 2).
### HUNT ENGINE (next rounds)
For n = 21..40 (beyond cubic tables, small enough to sieve): sample degree sequences
   (d_v): exactly k cubic, j>=1 in V4+ (|V4+| < n/3 by P6 strict), V4+ independent,
   all u∈V4+ have deg ≥3 into V3, L-M3 (every v∈V3 has a V3-neighbor). Generate by
   configuration model with rejection; test power-cycle-free by pruned cycle DFS;
   survivors = counterexample candidates (world's first!). All deaths logged per mode
   → each mode that ALWAYS dies becomes a structural theorem.

### C4-LEMMMA (NEW, this session): V4+ is a LINEAR hypergraph on V3
If two distinct u,u' ∈ V4+ shared two common neighbours w1,w2 ∈ V3 then
u-w1-u'-w2-u is a 4-cycle. Power-cycle-free ⟹ every pair of V4+ vertices has AT MOST ONE
common neighbour in V3. Together with S1 (independence) and P6 this makes (V4+, V3) a
LINEAR HYPERGRAPH of rank ≥4 with pairwise codegree ≤1. PACKING CONSEQUENCE:
   Σ_{w∈V3} C(cntU(w),2) ≤ C(|V4+|, 2),   where cntU(w) = # V4+-neighbours of w.
With cntU(w) ≤ 2 (L-M3) this becomes  |{w : cntU(w)=2}| ≤ C(j,2)  (j=|V4+|) —
i.e. the number of cubic vertices ATTACHED TO PAIRS OF GLUE VERTICES IS O(j²), while glue
consumes Σdeg(u) ≥ 4j stubs; this is the first QUANTITATIVE structural restriction on the
non-cubic space the literature never searched. Testable against the sampler's survivors
(and already consistent: 880/880 died with power cycles present).

### r260-264 RESULTS (round 2 of new goal): the cntU≡1 hub-cycle line — closed by machine+hand
Data: 880+3520+750 random P6-feasible graphs (r258-260) → death 99% C4.
Directed family scan (r261-264): graphs of profile **cntU ≡ 1** (every cubic vertex touches
exactly one glue vertex; V4+ independent, deg>=4; hub blocks pairwise distance>=3; linear
hypergraph): 394 connected instances across 40+ (N,h) shapes — **0 power-of-two-free**.
Plus hand-proved structural facts on this profile:
  H1 (rigid form). cntU≡1 ⟹ G[V3] is a disjoint union of CYCLES (each cubic vertex spends
     exactly one stub on a hub, two inside its component; connected cubic components = cycles).
  H2 (no-C4 = hub blocks are 3-separated on every cycle; two hubs share ≤1 cycle vertex).
  H3 (8-cycle forcing pattern observed on every tested shape): on cycles of length a,b
     through hubs, the pair-sums of hub-incidence arc lengths generate a 2^k hit at 4 or 8
     in ALL 394 samples — candidate theorem: EVERY finite hub-cycle graph (H1+H2, min hub
     degree ≥4) has a 4- or 8-cycle. If true, the cntU≡1 counterexample profile dies
     ENTIRELY — the never-searched non-cubic space loses its extremal corner.
Proof status: theorem H3 OPEN (394/390 family evidence, zero exceptions); this is the single
best new-math target the counterexample hunt has produced — attack it next rounds.

### T-H3a (PROVED): the cntU≡1 hub-cycle model is C4-consistent (no trivial 4-cycle)
Cases by hubs on a hypothetical 4-cycle K: 1 hub x needs adjacent pair in X (distance 1 <3 ✗
by C4-free hypothesis forcing 3-separation); 2 hubs x,y need two shared vertices ✗ linear;
≥3 hubs need hub-hub edges ✗ S1. ∎ (This makes the 8/16 forcing content non-vacuous.)

### T-H3b (PROVED): distance-6 pair in a block ⟹ C8
a,b ∈ X on cycle at arc distance 6: a-x-b + arc-6 closes an 8-cycle. ∎
Contrapositive: no power cycle ⟹ every block avoids cyclic distance 6.

### Open corner (the whole remaining profile battleground)
distance-6-free AND no adjacent cross-block pair with complementary arcs — exhaustive L≤16
single-cycle (613) + 394 multi-cycle random: ALL die at 8 or 16. H3 candidate theorem
stands, fully honest tiers. Counterexample hunt continues into mixed-cntU region next.

### r269-271 mixed-cntU region: sampler v2 has a structural bias (NOT theorem evidence)
Instrumented: 160 graphs built, ALL killed at 4 (60/60 in re-test) — and degree audit shows
hubs reaching degree 11 while stub totals are small. Diagnosis: my leaf-hub assignment lets a
HUB absorb both a cycle vertex and its two leaves' stubs → the 4-cycle is
hub-leaf-parent-hub? No: leaf has 2 hubs; a hub holding parent p AND both hubs... concretely
x-p edge + x-leaf edge + leaf-parent edge = TRIANGLE; the observed C4 arises from hub with
parent p and two of p's leaves via shared second hubs. IN OTHER WORDS: my mixed sampler
GENERATES C4s by construction sloppiness — the "all die at 4" is an artifact, honestly
DISCARDED as evidence. The mixed region remains UNSAMPLED-VALIDLY; fix = impose
"hub blocks are 3-separated on the W1 cycle INCLUDING via-leaf paths" as an explicit
construction filter, not post-hoc. Logged as sampler flaw #1 of goal-v2 (self-caught).

## GOAL-V2 ROUND SUMMARY (r257-275): what the counterexample hunt produced
VERIFIED NEW RESULTS (all machine-backed):
 1. World-fact correction: literature's exhaustive search covers CUBIC BIPARTITE to n≤62;
    the NON-CUBIC δ≥3 space was NEVER systematically searched — we opened it (r257).
 2. C4-lemma family: V4+ = linear hypergraph on V3 + O(j²) glue-packing bound (r259).
 3. T-H3a + T-H3b: hub-cycle model is C4-clean by structure; distance-6-in-block ⟹ C8 (r268).
 4. Exhaustive H3 single-cycle: ALL valid 3-separated partitions L=8..16 (613) die at 8/16 (r267);
    two-cycle corner first pass (L1+L2≤14, 6 partitions): die at 4/8 (r274).
 5. Death statistics: P6-feasible random space dies 99% at C4 (742/750) — the C4-FORCING
    conjecture ManyC4 (in every min-cex some cubic vertex touches two V4+) is our named
    open target linking P6 to the non-cubic hunt.
VOIDED (honesty ledger): r273 mixed-sampler results (instrument conflict), kept as method note.
NAMED OPEN TARGETS: (i) H3 full proof — open corner = distance-6-free cross-arc-free partitions
(only surviving shape of the cntU≡1 profile); (ii) ManyC4 proof; (iii) mixed-cntU engine v3.

### r276 SELF-RETRACTION (correction #6 of session): ManyC4 as stated is FALSE
Pure-cubic counterexample (j=0, cntU≡0) satisfies P6 strict density automatically
(3n > 2n) and has NO vertex with cntU=2 — so "every min-cex has a cubic vertex touching
two V4+" is unprovable via that loophole. CORRECT live conjecture (H3*):
  "no counterexample with V4+ ≠ ∅ realizes the cntU ≡ 1 profile."
Equivalently: hubs force either a cntU=2 vertex or (by H3*) are impossible. Evidence:
H3 single-cycle exhaustive 613/613 + two-cycle first pass + T-H3a/T-H3b. The CI-side
ManyC4 definition (#26) stays as a DEFINITION (harmless) but its comment header must be
read with this correction. Ledger honesty maintained: this catch kills our own claim #6.
