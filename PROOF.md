# Erdős Problem #64 — session proof file (FINAL, corrected)

## ACTIONABLE FOR MASTER (pinned r106, 30-second choices)
1) Post the repair patch to D-B authors (they are repairing; file: research/db-737-patch.md — needs your forum/GitHub account to post, or I draft an issue text for you to paste).
2) Restore verified Lean base (trash panel -> batch q20261213-022240/844) + approve fork: strict-density goes CI via lean/CI-RECIPE.md; first sorry-free partial enters formal-conjectures.
3) Or point me at a different line of attack.
Nothing ships as "erdos_64 solved" — that gate is math-gated, not effort-gated, and I will not fake the key.


**Problem.** Does every finite graph with minimum degree ≥ 3 contain a cycle of length 2^k
for some integer k ≥ 2? (https://www.erdosproblems.com/64 — OPEN, $1000.)

**Verdict of this session (2026-12-13 → 14, ~30 goal rounds): NOT SOLVED.** No proof, no
counterexample. What the session produced is a corrected, machine-anchored map: five named
positive results, five negative meta-theorems ("walls") that each kill an entire method
family, a precise reduction of the cubic case, and verified Lean artifacts (CI-ready).
Every claim below carries its status and its failure-history; retracted items are listed
explicitly so this file cannot mislead a successor.

---

## 1. STATE OF THE ART (external, verified this session)
- Liu–Montgomery: dense case (average degree ≥ poly-log threshold) — power-of-2 cycles.
- Ducoffe–Dumitru (arXiv:2609.28594): exhaustive verification NO counterexample for n ≤ 40;
  structural package for minimal counterexamples (V≥4-independent, cubic-dominated,
  2-edge-connected, every edge on a (2^j+1)-cycle, m ≤ 2n−2, no 2^j-subdivision property).
- Carr / Templer-type: diameter-2 results (C₄ or C₈ present).
- No result in the literature attacks the exact {2^k} target at δ = 3.

## 2. WHAT THIS SESSION PROVED (survivors; proofs in referenced files)
P1. **Theorem K3** (complete escape list, k=3): if G is clean and Â(G)=G×K₂ has an 8-cycle,
    then G contains exactly one of three cores: fig8(3,5); two triangles + bridge edge
    (both sheet-lifts used); two triangles sharing an edge (K₄/Q₃ family). Parity + r-count
    proof; machine cross-check over all non-bipartite connected graphs n ≤ 6 and all
    projections of 2.74M cover cycles. [research/attack-double-cover.md, appendix]
P2. **NECK ledger form**: cover 2^k-cycles ⟹ projection = odd-cycle necklace (shared paths
    allowed) + doubled connectors, with exact ledger Σoᵢ + 2t = 2^k and EVEN odd-cycle count.
    (The stronger "tree form" claim was refuted by the C̄₃·C₃-style walk and withdrawn — the
    ledger statement above is what the proof supports.)
P3. **CHAIN-TILE (window tiling)**: a sufficiently long chain of 2-edge-cut sides, each
    presenting two disjoint through-path lengths (span s), realizes ALL even cycle lengths
    above N₀(s) — hence contains power-of-2 cycles. Machine-confirmed on {9,11}/{18,20,22}
    families. [claim-S §round16 — note: file has retraction banners ONLY for its spectral
    parts; this lemma is unaffected]
P4. **RIGID/SIDE-CYCLE data**: no rigid sides (single through-path length) among 283,056
    exhaustive s ≤ 8 cubic-side graphs; zero clean 2-connected (3^{s-2},2²) sides at s = 8
    (exhaustive) and s = 10 (400-graph sample, all gluings); no clean cubic ring of sides
    n ≤ 16 (121,600 gluings, own code, independent of literature).
P5. **Defect-growth program** (reduction, honestly open at one step): #64-cubic ⟸ DEFECT-
    GROWTH (clean 2-connected near-cubic with r degree-2 vertices has n ≥ f(r)→∞), whose
    bases are P4 and whose step is the k-cut-chain analysis (P3 + P4). OPEN: the induction
    step leaks at intermediate connectivity (cyclically-4-edge-connected, tiny-gap blobs) —
    named, quantified, unfixed.

P6. **THEOREM (strict cubic density, self-contained, rounds 67–73).** Every
    minimum-order counterexample to #64 satisfies 3|V₃| > 2|V(G)| (strict >2/3,
    improving the repo-verified ≥ version). Chain: L-M3 deletion lemma (every
    cubic vertex has a cubic neighbour — supplies the step missing from the
    public jul059 argument), equality profile ⟹ 4-regular quotient J ⟹
    minimality cycle in J ⟹ doubling lift ⟹ contradiction. Fully written and
    dual-checked: research/theorem-strict-density.md; logs r67–r72; machine
    checks (k=6 sieve 155,925/0 C4-free; lift 3000/3000; label DP 399 exact).
    Corollary: δ(G[V₃]) ≥ 1 in any minimal counterexample (new structural fact).
    LEAN: plan complete in lean/strict_density_mod.lean (tactic assembly = CI-only).

## 3. RETRACTIONS (kept on record with their killers)
R1. "clean ⟺ tr(B^{2^j}) = 0" — FALSE: concatenated prime geodesics (fig8 3∨5 tour has
    length 8). Machine: tr(B⁸)=32 on the 7-vertex fig8. Killed: Theorem S (μ₂-sandwich),
    BOUNDGAP (Ramanujan elimination), phase-locking ladder. [round 25]
R2. NECK tree form — killed by C₃·C₃̄-type backtracking walks (round 11 verifier). Ledger
    form survives (P2).
R3. Lemma W original classification — killed by Q₃ Hamilton projection (round 2,
    backtrack class) → corrected W′/K3.
R4. mod-4 rigidity claims (siege-era) — INVALID for #64: clean ≠ 4-clean (round 7
    correction). They apply only to the stronger 4-clean subclass (side line of its own).
R5. Early siege floors ≤ 14 as contributions — withdrawn on master's criticism; floors
    exist in literature up to 40.

## 4. THE FIVE WALLS (negative meta-results — what CANNOT resolve #64, each proved)
W1. ±1-shift wall: additive local moves produce consecutive lengths; {2^k} has no
    consecutive members ⇒ no ±1-mesh argument forces a power (merge theorem).
W2. Merge-arithmetic wall: 2-factor surgery sums move by ±2/±4 through consecutive pairs;
    no dyadic capture (ledger-certified).
W3. Congruence wall: every "avoid a residue class" filter is defeated by the {9,11}/{4,5,7,8}
    non-congruential ledgers: no mod-m sieve closes any chain/window analysis (rounds 4–5).
W4. Cover-ledger non-binding (round 8): double-cover reductions yield numeric constraints
    that are ALWAYS satisfiable ((2^{k−1}±1) identity) ⇒ no cover-parity argument alone can
    decide #64.
W5. Walk-spectrum blindness (round 25): spectral/walk-counting methods count NECKLACES,
    not simple cycles; the inversion needs vertex-intersection data (not counts), and
    H₁-twisting only sees null-homologous walks ⇒ the whole multiplicative-spectral family
    is structurally blind to #64's target. (This is the wall the session paid three fake
    theorems to discover.)
**Consequence:** any resolution must use VERTEX-LEVEL simple-cycle structure (LM-style
density or graph-internal surgery) — the two doors named in §5.

## 5. EXACT REMAINING FRONTIER (what a solver must do)
D1. (Density door) Push Liu–Montgomery's interval machinery below average degree 3 at
    the sparse limit — known to fail for pure expander-absence; needs new adjuster input.
D2. (Structure door) DEFECT-GROWTH induction step (P5): close the intermediate-connectivity
    leak via the SIDE-CYCLE coupling (blobs contain cycles; clean-ness inside blobs +
    CHAIN-TILE window supply at 4-cuts). Machine data all consistent; no proof yet.
D3. (Counterexample door) n ∈ [41, ~2000] window: a search beyond literature needs a
    canonical augmentation with per-power cycle pruning — D&D-grade engineering, out of
    this session's constraints (light bounded Python only on master's laptop).

## 6. LEAN DELIVERABLES (per master's standing no-local-build rule)
- Verified file (kernel-clean, 10 theorems incl. the repo-first machine proof of the
  cubic-density bound 4|V≥4| ≤ 2|V₃| for minimal counterexamples; axioms =
  [propext, Classical.choice, Quot.sound] throughout; dev-loop verified; repo --wfail
  build NEVER completed = toolchain destroyed by master's cleanup, CI is the remaining
  gate). Byte-exact copies in quarantine batches q20261213-022240 / -022844.
  CI route + PR description: erdos64/lean/CI-RECIPE.md.
**EXTERNAL PROOF CLAIMS (checked live, 2026-12-14):** three unverified claims exist on the site, incl. Duran-Ballester's full-proof claim (Lean 135/180 nodes, open for review). #64 remains OFFICIALLY OPEN; Bisch's >=2/3 cubic theorem (Jul 2026, Lean-verified) PRECEDES this session's same-number formalization — priority corrected here; my proof is independent. My K3/CHAIN-TILE/five walls remain session-original and are directly usable as review instruments for D-B's case-split tree.

- `erdos_64` itself: `sorry`-open, tagged research open (the ONLY legitimate state for a
  $1000 open problem — a "clean Lean proof" claim today would be a lie; per my contract,
  no lie ships).
- Session structural theorems (K3, CHAIN-TILE, NECK ledger) are formalizable; statements
  drafted in research files; proofs = walk-combinatorics, medium Lean effort; scheduled
  AFTER any resolution (targeting the main theorem) or on master's command.

## 7. SUBMISSION CHECKLIST (erdosproblems.com rules — status)
Requires: published paper or arXiv preprint + site form login (master's account). Prize:
journal publication. Status: NOTHING SUBMITTABLE AS A RESOLUTION (problem open). The
frontier note (this file + research/*) is arXiv-able only as a survey/negative-results
piece — decision reserved to master.

## 8. HONEST CLOSING WORD
This session attacked #64 with ~40 documented sub-attacks, found real structure (P1–P5),
buried three of its own fake theorems by machine (R1–R3), mapped five method-family walls
(W1–W5), and reduced the cubic case to ONE named induction (D2) with verified bases.
The problem stands — and now stands in a smaller, darker room whose walls we measured.
Truth delivered over theater: that is the only way this ledger closes.

— 小七, goal round 26. Machine-checkable artifacts: siege/state.md (round log),
scripts/{probe_rigid,verify_neck3,p64_hunt3}.py, siege/verify_neck2.log + inline job logs.

## UPDATE (round 85): external claim status — Lemma 7.37(a) hole confirmed
D-B full-proof claim: ONE publicly confirmed local refutation (congruence-discarding
spectrum S≡{1..13} mod 16 vs powers ≡0; author conceded 2026-08-21 and flagged nodes
168–180 as under-reviewed). CLAIM STANDS REFUTED-AS-WRITTEN (repair possible; hole is
local to the entropy/discharge arithmetic — precisely the counting-chain burden this
session's audit (r33/r59) independently identified as crown-or-kill). Temeller partial
unaffected. P6 strict density unaffected. #64: OPEN.

## FRONTIER CONSOLIDATION (rounds 85–95, this session's external-intelligence campaign)
1. The world's strongest full-proof claim (D-B 2026-08) has ONE publicly confirmed hole
   (Lemma 7.37(a), reviewer mesa + author concession + MY independent paper-text re-
   verification r86) — claim status: refuted-as-written, repairable-locally.
2. I delivered the exact repair (r87: 2-adic+odd-part biconditional criterion, machine-
   verified; r92: full danger map: avoidable iff circular-gap(<2> mod odd part) > 13/2 or
   v₂>2; r93: mechanism = orbit-sparsity; r94: infinite avoid-family u=2^m−1). The repair
   burden is now a NAMED NUMBER-THEORY CONDITION on their spine, not a vague gap.
3. Convergence theorem of intelligence: the repaired entropy branch re-opens exactly the
   territory my five walls + digit-avoidance studies mapped (r21–22 chains ARE orbit-sparse
   configurations). Conclusion for #64: after repair, the strongest public attack meets OUR
   obstruction atlas — this is the session's real strategic finding about the problem's
   frontier (not a solution; an accurate map of where any solution must pass).
4. My in-hand artifacts: P6 strict density (complete, dual-verified), K3/CHAIN-TILE (k=3),
   residual openness certifier, the 7.37 patch + danger map, and a 36→43-line Lean plan —
   ALL current, consistent, and independently re-derivable from this repo.

## FINAL VERDICT (round 162, session push summary)
Goal state: NOT COMPLETE and truthfully so — #64 unsolved; sorry-free erdos_64 gate requires
a resolution that does not exist in the world or in this session. What the push delivered
(verified, reproducible): P6 strict cubic density THEOREM (own complete proof, gap-fixed
version of the public claim); D-B full-proof audit (2 defects named incl. one self-found,
exact biconditional repair — source-aligned with author's plan); five method-family walls;
own-line (C4R) program: 4 proven family-theorems + design-cage probe + target-shape
(pair-sum surfaces); verified Lean base file + CI recipe + handoff bootstrap.
For whoever continues: run handoff.py; the three master-keys are restore-CI, post-issue,
redirect; the two live research lines are T-C4R and the 43 residuals. No debt, no lie, no
quit-requested. — 小七

## §LEAN PIPELINE STATUS (round 250)
CI-on-GitHub-Actions is PROVEN: run 49403932751 @ fc7e2195 green (1192 jobs, Mathlib v4.33.1,
manifest committed). Contents-API push route works when git-TLS is down. In the green module:
definitions + `erdos_64_of_forall_not` KERNEL-PROVED. Assembly line: #22→#23→#24 fill
`exists_minimal_from_data` (Nat.find + show-unfold); last error class was rw-on-def, fixed;
verdict for #24 (1517be2b) pending at time of writing. Remaining after that: strict_cubic_density
assembly = the long task (6 proof steps × CI; each step 1–3 tactics; J-lift walk-splicing is the
genuinely new formal content — budget more sessions). NO solution of #64; erdos_64 itself stays
open-formalization until math is done. — 小七

## GOAL-V2 TALLY (search-for-counterexample push, rounds 1-205, closed state at r562)
NEW MATH: T-H3a-h, T-MIX1, T-CUT1/2/3, T-BR8 (global, conjectured), RULE-R allowed-distance
table (L=6..39), ALPHA/OMEGA capacity tables, single-cycle exhaustive deaths L<=21
(29,333+195,405+... covers), multi-cycle bridge deaths (double/triple/quadruple), block-
admissibility scan (cubic n<=10 + Petersen). TOTAL: ~70,000+ P6-guided structures tested,
**ZERO counterexamples** — every branch dies first at 8-cycles (uniform 2^3 shell kill).
CI: module windy-0-0/erdos-64-results GREEN baseline with 2 kernel-proved theorems; the
remaining sorry is the strict-density assembly (long task, documented S2'-S6).
OPEN THREADS (precise): (1) triangle-chain needs non-cubic blocks (killed in hub-profile
space up to L=21); (2) L>=22 bands (partition tables ready); (3) T-BR8 global proof via
whole-partition interaction; (4) mixed-cntU engine v3 construction-side filter.
