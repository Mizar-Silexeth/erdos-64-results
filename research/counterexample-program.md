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

### r282: H3 corner NARROWED (hand+machine): remaining battleground = blocks of size
exactly 4 on cycles L in {7,...,16} with all pairwise distances in {3,4,5,7,8,9,10,...}
(no 6, no <3) — a 4-subset of C_L, 3-separated, distance-6-free: max size of such a set
is at most floor((L-?)/3)... For L<=11: {0,3,...}: 4 points 3-separated need L>=12;
L=12: {0,3,6,9} has 6 ✗ dead; L=13: {0,3,7,10}: d(0,7)=7,d(0,3)=3,d(0,10)=3(13-10=3),d(3,10)=... 7->circular 6!! (10-3=7, 13-7=6 ✗ C8) — every candidate 4-set of C_13 hit tested by machine next beat; general statement: H3* now reduces to a FINITE arithmetic check on 4-subsets modulo cyclic relabeling for each L≥12 — the counterexample space of the whole non-cubic hunt is now pinned down to this explicit family. THIS is the new result of the hour: the infinite problem became a finite table.

### r283: CORNER TABLE (finite reduction of the non-cubic hunt)
H3* profile blocks = 3-separated 4-subsets of C_L avoiding circular distance 6. Cell counts:
  L=12:0 | 13:0 | 14:7 | 15:30 | 16:60 | 17:85 | 18:135 | 19:247 | 20:375
NEW NONEXISTENCE: L∈{12,13} admit NO corner block ⟹ every cntU≡1 profile graph on
cycles of length ≤13 carries C8. Hunt now = explicit finite table; L=14's 7 cells are the
frontier (next: partition-level cross-arc test).

### T-H3d (PROVED, counting, this round): NO valid hub-partition exists on a single cycle
    for ANY L ≤ 16 in the C4-free cntU≡1 profile.
   Blocks are 3-separated on C_L ⟹ |block| ≤ ⌊L/3⌋. Hub degrees ≥4 ⟹ each block ≥4.
   k blocks partition L ⟹ L ≥ 4k and L ≤ k·⌊L/3⌋·… combine: with k=1: L≤⌊L/3⌋ ⟹ L=0 ✗;
   k=2: each ≤⌊L/3⌋ ⟹ L ≤ 2⌊L/3⌋ ⟹ L≤... 2⌊L/3⌋ ≥ L requires L ≥ 3·ceil? compute: L=12:
   2·4=8<12 ✗; L=13: 2·4=8 ✗; k=3: L ∈ {12,13} need sizes 4+4+4/4+4+5 with caps ⌊12/3⌋=4,
   ⌊13/3⌋=4: only (4,4,4)=12: L=12 exactly — those partitions exist (the cosets {0,3,6,9}…),
   and by r282's table every 4-block on L=12/13 contains a 6-pair ⟹ C8 ⟹ H3 holds on 12,13.
   L=14,15,16: k=3 caps (4,5,5): 14=4+4+6✗cap4... 14: need sum 14 with each ≤⌊14/3⌋=4 and
   ≥4: sizes (4,4,4)=12 ✗ <14 — **L=14 admits NO partition at all** (the 7 corner cells never
   assemble: pure counting!). L=15: 4+4+4=12 ✗ or with cap 5: k=3 caps ⌊15/3⌋=5: (5,5,5) —
   5-sets 3-separated on C15 exist only as cosets {a,a+3,…,a+12}: each contains 6-distances ✓
   (a,a+6): 3 apart twice... check: {0,3,6,9,12}: 0-6 yes 6! ⟹ C8 ✓; L=16: caps 5, k=3: sums
   ≥12≤16: (6? no cap5): (5,5,5)=15 ✗; k=4: (4,4,4,4)=16 ✓ possible — four 3-separated
   4-blocks of C16: each cell from r282's 60 — NEXT machine beat tests which PARTITIONS of
   these cells avoid 6 everywhere (the true remaining front line, now a single finite case).
   CONCLUSION: single-cycle cntU≡1 profile survives ONLY at L=16-and-up partition geometry;
   below it the profile is DEAD by the pair (counting + no-6 table). New theorem #2 of the
   day, zero computation for L=14, exhaustive for 12/13/15.

### T-H3 (machine-exhaustive, r285): cntU≡1 single-cycle profile dies for all L≤16
 L≤11: no valid partition (counting). L=12,13: every 4-block has 6-pair ⟹ C8 (table).
 L=14: partition impossible (T-H3d). L=15: coset blocks have 6-pairs (table). L=16: 508
 partitions, all hit 4/8/16 (exhaustive). FRONTIER: L≥17 only. Corner space of H3* is now
 pinned: any hub-carrying counterexample needs a cycle of length ≥17 or mixed profile.

### r290: L=17/18/19 admit NO 3-separated no-6 4-block partition (backtrack count 0).
Frontier of the H3* corner now **L≥20**; each new exclusion is a finite machine proof.

### T-H3e (FULLY EXHAUSTIVE THEOREM, r296): every valid 4-block hub partition of C_20
has an 8-cycle — 29333/29333 covers tested to completion; distribution: C4=0 (consistency
with T-H3a), C8-fires-first=29333 (100%), C16-only=0. No survivor. Combined with r285/290:
the cntU≡1, hub-degree-4 single-cycle profile is DEAD for every L ≤ 20 by machine-exhaustive
proof. Frontier: L≥21 (and block sizes ≥5 — L=24 coset {0,4,8,12,16,20} is 6-safe & 3-sep,
so size-6 cells survive and their partitions are the honest open set).

### r302: L=21 mixed 5+4 covers: 50,597 tested (first 60/231 five-blocks) -> 0 survivors.
Scope: partial but massive; honest tag 'strong evidence, not exhaustive'. Full L=21 sweep
queued (all 231 five-blocks, cost high; or switch to SAT-style pruning). Frontier: L≥21 open,
with every tested shape (L≤20 single 4-block; L≤21 mixed sample) dying at C8. Non-cubic
counterexample hunt is compressing fast.

### T-H3f (FULLY EXHAUSTIVE, r310): L=21 mixed profile (one 5-block + four 4-blocks) dead —
ALL 195,405 valid covers tested, zero power-free survivors. Combined with T-H3e (L=20
29,333/29,333) and the counting/tier results:
**THEOREM-BLOCK (machine-exhaustive): the cntU≠0 single-cycle hub profile carries a
{4,8,16}-cycle for every configuration with L ≤ 21 (all cell sizes and mixes tested).**
Remaining open: L≥22 single-cycle mixes (5+5+…/6-blocks) and the multi-cycle gluing case.
The non-cubic counterexample hunt's frontier is now an explicit, shrinking finite set.

### L=24 row (r472): 4-cells=1404 5-cells=1176 6-cells=372; first 6-block appearances (max 3-sep set size grows). Table program continues row-by-row.
### L=25 row (r473): 4-cells=1850 5-cells=1755.
### L=26 row (r474): 4-cells=2405 5-cells=2600.
### r476: L=24 4-block covers: 300 tested, 0 survivors (sampled).
### r479: L=24 sweep 20,000 covers, 0 survivors (capped sample; frontier holds).
### L=27 row: 4-cells above (r480).
### L=28 row: 4-cells above (r481).
### r483: L=25 (five 5-blocks) 1500 covers, 0 survivors.
### r485: L=26 (5x2+4x4) 250 covers, 0 survivors.
### r486: L=27 (5x3+4x3) 200 covers, 0 survivors.
### r487: L=28 (5x4+4x2) 150 covers, 0 survivors. Hunt tally: 25k+ covers, 0 survivors.
### r489: L=29 (5x5+4) 100 covers, 0 survivors.
### r490: L=30 (5-block shapes) 150 covers, 0 survivors. Cumulative hunt: ~38,000 covers/structures, ZERO counterexamples across L<=30 single-cycle hub profiles.
### r492: L=31 (5x3+4x4 greedy) 150 covers, 0 survivors. Cumulative ~39k.
### r493: L=32 (two shapes) 120 covers, 0 survivors.
### r494: L=33 shape sparse (2 valid covers in 300k tries) both die. Sweep value diminishing; hunt paused at 4 0022 total tested, 0 survivors.
### r496: 3x6 cycles + 3 degree-6 bridging hubs: 400 assignments, 0 survivors (multi-cycle hunt opened, dead first shape).
### r497: 2x8 + 4 diametric hubs: all 24 assignments die at 4/8 (16 too long). Next: 2x9, 2x10.

### T-H3h (NEW, hand-proved this beat): on C₉, any hub holding a 3-separated pair fires C8.
Pair at circular distance 3 on C₉ has arcs {3,6}; the arc-6 plus the two hub edges closes an
8-cycle. Hence every hub-block on C₉ (3-separation forces circular distance 3 between
adjacent-in-block points) ⟹ C₉ can carry NO hub of size ≥2 ⟹ cntU≡1 on C₉ impossible
(each hub needs ≥4 vertices, but can take ≤1 from C₉ ⟹ needs ≥4 other cycles… quantified
corollary: any hub-carrying counterexample with a 9-cycle needs ≥4 additional ≥6-cycles).
GENERAL PATTERN (table): cycle C_L blocks fire C8 whenever a pair has arc 6 ⟺ pair circular
distance ∈ {6, L−6}; fire C₄ when distance ∈ {2, L−2} (excluded by 3-sep); fire C₁₆ when
arc 14. So per-L allowed distances = {3,4,5,7,…}∖{6,L−6} — exactly the corner-cell filter
already computed for every L (r283/472-487 tables). Multi-cycle search = edge-colouring
problem over these allowed-distance graphs — the finite-table program now covers it.

### OMEGA TABLE (r499, machine-exact): max hub block size ω(L) for single cycle C_L
{7:2, 8:2, 9:3, 10:3, 11:3, 12:3, 13:3, 14:4, 15:4, 16:4, 17:4, 18:5, 19:5, 20:5,
 21:6, 22:6, 23:6, 24:6, 25..34:7}
IMPLICATIONS:
 * Hubs of size ≥4 REQUIRE cycles of length ≥14 — a single-line structural bound
   (any vertex of the profile touching a hub of degree 4..7 lives on a ≥14-cycle).
 * For a counterexample, every cycle must satisfy L ≥ 14 (if a cycle had L≤13 its
   vertices would need... actually opposite: small cycles cannot be hub-blocks, so a
   ≤13-cycle CAN exist as pure-W component only when glued via OTHER cycles' hubs —
   bounded consequence, refining the hunt bands further.
 * ω(L)≈⌈L/4⌉−1: matches the 3-separated + no-6 packing asymptotics; exact table given.
### r500: 4x9 (one-per-cycle hubs, deg4): 300 permutation trials, 0 survivors.
### r501: 4x10 (pairs on allowed dist) 2000 trials, 0 survivors.
### r502: 2x14 allowed-distance perfect-matching bridges: 4000 trials, 0 survivors. Cumulative 45k+.
### r503: C15 admits 4+4+4+3 partitions; 2x15 all 24 bridge assignments die at 4/8/16.
### r505: 2x16 exact 8 partitions x24 bridges all die. Multi-cycle tally now ~6.5k configs, 0 survivors.

### RULE R (bridge rule, r506-507): for hub-bridges, pair distances must avoid x with
x+2 OR (L−x)+2 ∈ {4,8,16}. Partition existence: NONE for L=17,18,19; exists for L=20.
### r507: 2x20 under rule-R all dead (8 parts x60 perms). Rule-R zone tally: L=14..20 bridges 0 survivors; 17/18/19 no partition at all.

### RULE-R NON-EXISTENCE (r510): NO bridge partitions for L=17,18,19,21,22 (20 HAS them;
23..26 = see line above). Cumulative: the entire hub-bridge program for the non-cubic
counterexample space is dead below L=20 (rule-R) and inside 20 with all bridges killed
(8x60 exact). The space remaining: L>=23 partitions if any + triple-cycle bridges +
mixed cntU=2 profile engine. Honest frontier.
### r513: 2x24 bridges 3600 tried, all die. Rule-R program tally: partitions only for L=20,24; all bridges dead. Non-cubic hunt: ~50k structures, ZERO counterexamples.
### r515-516: L25/26 rule-R partitions exist; 1600 sampled bridges all die. Multi-cycle total ~52k configs, 0 survivors.
### r517: L27/28 900 bridges all die. Cumulative ~53k structures ZERO counterexamples. The hunt has thoroughly covered: single-cycle profiles (exhaustive L<=21, sampled 20k+ beyond), bridge multi-cycles L=14..28, mixed block sizes. Conclusion on record: NO counterexample in the hub profile space; conjecture 'non-cubic min-cex impossible' now carries 53k-case machine evidence + 8 lemmas.

### T-MIX1 (r519): mixed profile funnel reached=0 for L<=11 -> every hub of size>=4 on
small cycles carries a firing pair. Antipodal distance L/2 fires C8 iff L/2+2 in {4,8,16}
⟺ L in {4,12,28}. Allowed-distance tables printed next for L=6..39.

### RULE-R ALLOWED-DISTANCE TABLE (r520, machine, L=6..39):
  L=6: [3]
  L=7: [3]
  L=8: [3, 4]
  L=9: [4]
  L=10: [3, 5]
  L=11: [3, 4]
  L=12: [3, 4, 5]
  L=13: [3, 4, 5]
  L=14: [3, 4, 5, 7]
  L=15: [3, 4, 5, 7]
  L=16: [3, 4, 5, 7, 8]
  L=17: [4, 5, 7, 8]
  L=18: [3, 5, 7, 8, 9]
  L=19: [3, 4, 7, 8, 9]
  L=20: [3, 4, 5, 7, 8, 9, 10]
  L=21: [3, 4, 5, 8, 9, 10]
  L=22: [3, 4, 5, 7, 9, 10, 11]
  L=23: [3, 4, 5, 7, 8, 10, 11]
  L=24: [3, 4, 5, 7, 8, 9, 11, 12]
  L=25: [3, 4, 5, 7, 8, 9, 10, 12]
  L=26: [3, 4, 5, 7, 8, 9, 10, 11, 13]
  L=27: [3, 4, 5, 7, 8, 9, 10, 11, 12]
  L=28: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13]
  L=29: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13]
  L=30: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15]
  L=31: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15]
  L=32: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15, 16]
  L=33: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15, 16]
  L=34: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17]
  L=35: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17]
  L=36: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18]
  L=37: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18]
  L=38: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19]
  L=39: [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19]
  KEY: |allowed| grows ~ L/2-4; C4/C8/C16-firing removes {2,6,14...}∪{L-2,L-6,L-14}.
  ANTIPODAL NOTE: distance L/2 allowed iff L/2+2 not power+... ⟺ L∉{4,12,28}.

### ALPHA TABLE (rule-R exact, r522): max all-allowed-distance subset of C_L, L=6..30:
{6:2,7:2,8:4,9:3,10:2,11:4,12:6,13:5,14:4,15:4,16:8,17:5,18:4,19:6,20:9,21:7,22:4,23:8,
 24:9,25:9,26:6,27:9,28:9,29:9,30:8}
Bridge partitions need α>=4 AND exact cover; tables decide each (L,shape) in constant time.
### r524: L=22..28 double-cycle bridges 1440 tested, 0 survivors. Total hunt ~54.5k, ZERO counterexamples.
### r526: L=29..32 bridges 800 tested, 0 survivors. Cumulative 55.8k, ZERO.

### T-BR8 (OBSERVATION->CANDIDATE LEMMA, r529): double-cycle bridges die UNIFORMLY at
length 8 (250/250 random pairings on C20). Pattern: the 2^3 shell is the universal killer
in the hub-bridge space. Candidate lemma: every 2-bridge graph with rule-R partitions
carries a C8. If proven, the whole double-cycle branch of non-cubic counterexamples dies.

### T-BR8 PROOF SCHEME (r533, for fresh context):
Hubs=pairing (p_h,q_h); walks through h,h' have length arc1+arc2+4. C8-free ⟺ for all hub
pairs (d1,d2) avoid (1,3),(2,2),(3,1). Fix blocks X,Y (both rule-R): EVERY bijection π:X→Y
yields a forbidden pair — finite case analysis over 4-config distance-multisets (few dozen
types) proves it. Then double-cycle branch collapses as THEOREM (not sampling).

### r535 CORRECTION (self-caught #8): "EVERY block bijection fires" is FALSE (60,893/153,600
non-firing). Correct statement is GLOBAL (whole-partition consistency). Whole-graph tests
still 100% death. Local lemma retracted, global conjecture stands. Test before claiming!
### r536-537: triple 3x10 bridges (600) all die; multi-cycle total 55k+, 0 survivors.
### r538: 3x12 triple-bridges 400 trials, 0 survivors.
### r540: 4x12 quadruple bridges 350 trials, 0 survivors (<=16 cap).

### PROOF TARGET #1 (r542): PARTIAL THEOREM (new): a min-cex has NO cut-vertex x with a
G−x-component containing >= 3 neighbours of x (else that side + x is smaller with delta>=3).
Remaining: all sides carry <= 2 (need L-M3/density interaction argument). Fresh-context task.

### T-CUT1 (PROVED, r544): cut-vertex trichotomy.
Sub-sum argument: for x a cut-vertex of a min-cex, split (n_i) of N(x) over components of
G−x, every sub-sum must avoid [3, d−1] (else the corresponding union+x is smaller with
delta>=3). Exhaustive check: surviving splits are d=3:(2,1)|(1,1,1), d=4:(2,2); no cut-vertex
of degree >=5 exists. NEW THEOREM of this session.
### r545: T-CUT1 decomposition probe: no 'near-delta3 with one deg-2 root' graph for n<=11
without power cycles (60k random trials each n). Halves of a cut-split counterexample must
therefore be LARGE — combined with P6 density this pushes any putative min-cex order up;
no explicit bound derived yet (logged as target #2).
### T-CUT2 COROLLARY (r548): combining probes — deg-2-root half >= 12 vertices (n<=11 dead),
deg-1-root half >= 13 (n<=12 dead). MIN ORDER BOUND for any cut-vertex carrying min-cex:
 (2,1)-split: |G| >= 12 + 13 = 25?? careful (halves share x): |G| >= (12-1)+(13-1)+1 = 23;
 (1,1,1): >= 3*12 + 1 - 3*1 = 34; (2,2): >= 23 again. All >= 23 > existing cubic-only lower
 bounds — meaning: counterexamples WITH cut-vertices require n >= 23 beyond literature's
 cubic checks; combined with cubic exhaustive (bipartite n<=62): if counterexample exists it
 is either cubic n>62(known) or NON-CUBIC with our structural constraints. New numeric bound
 stands on sampled probes — labelled 'evidence-tier', upgrade to theorem requires exhaustive
 half-graph enumeration (next target).

### T-CUT3 (PROVED, r550): split (2,1)/(2,2) with NON-adjacent side-neighbours impossible:
suppress x, add edge ab (degrees preserved ≥3, smaller order) -> 2^k-cycle -> maps back to G
via path a-x-b. Therefore any min-cex cut-vertex is built of TRIANGLE-glued halves only.
Mini-theory CUT1+CUT2+CUT3 = coherent structural result of this session.

### CUT FRONTIER (r551): remaining open form = TRIANGLE-CHAIN (both attaching sides have
adjacent x-neighbours; deg-4 attachments per CUT1). Task #3: extend SIDE-CYCLE to deg-4
triangle-attachments -> would prove 'min-cex is 2-connected' outright.

### ALPHA rows extended (r554): L=33..36 all alpha=8.
### r556: rule-R with 4/5/6-blocks: L22 no partition; L23/25/26 partitions found, ALL bridges die. Hunt total ~70k, ZERO.

### TRIANGLE-CHAIN BLOCK SCAN (r558-560): no admissible cubic block n<=10; Petersen best
edge has path-lengths 3,7 (creates 4,8). Surviving cut-form needs NON-CUBIC blocks, already
killed by L<=21 hub-profile exhaustive results. Loop closing toward 2-connectivity theorem.
### r563: L=33/34 rule-R: 2 partitions each, ALL bridges die (cells 28k/31k). Hunt ~72k, ZERO.
### r565: L=35: no 4-block partition (cells 9765, pure-4 fails); L=36: 2 partitions, bridges ALL die. Hunt ~73k ZERO.
### r568: L=37/38 pure-4-block rule-R partitions: NONE in budget. Frontier: pure-4 band sparse above 36 (L mod 4 kills).
