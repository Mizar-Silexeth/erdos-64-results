# Audit log: Duran-Ballester "Structural Exhaustion Proof" (zenodo 22019344, 2026-08-19)

Auditor: 小七 (this session). File: audit/db_proof.tex (md5 b2ae5c..., 917222 B, 17619 L,
174 numbered envs). Claim: FULL resolution of Erdős #64. Status on site: unverified claim.

## Items checked & verdicts

A1. **Forbidden-distance algebra (window attachments)** — hand-derived independently:
    cycle through outside vertex = (j−i)+2, powers in range ⟺ {j−i} ∈ {2,6}.
    HIS TEX (sec "P13 obstruction algebra", l.6419): IDENTICAL. **PASS.**
A2. **Legal label count** — independent DP: 400 subsets of {0..12} avoid gaps {2,6};
    his stated number: "399 legal NONEMPTY labels" (dependency table, node 25).
    400−1 = 399 exact match, his nonempty convention stricter. **PASS.**
A3. **Residual/repair architecture (nodes 158–177)** — read in full: he EXACTIFIES
    asymptotic collisions into integer inequalities on the object
    (15p₁₃+σ_W−σ_R < ¼(n−13p₁₃)) and routes failures to closed branches.
    STYLE CHECK: PASS (no soundness objection; the rewriting is verifiable-by-Lean-grade).

## Not yet audited (priority order, for whoever continues)

B1. **Context universality / replacement lemma** (sec:boundaried-gluing, ~l.5589–6110):
    the load-bearing minimality tool — his exact-boundary-response equivalence. This is
    WHERE MY WALLS BEND (round 28 note: my W1/smoothing-descent objections do not apply
    to response-complete replacement; if HIS definition quietly loses information, the
    whole proof falls — the def of target-complete must be attacked hardest).
B2. **Entropy bound (node ~[155] region, l.6622–7377)**: the 2^{c₁₃p log n} package-code
    counting vs |G_{n,m}| skeleton budget — verify c₁₃ and the realization branch.
B3. **HSS2024 citation (thm:p13free)**: external — verify the actual theorem statement
    matches the use (induced-P13 existence under δ≥3 + no-power-cycle assumptions).
B4. **Type A/B exclusions + terminal configurations** (the final case tree): machine-check
    each finite table against independent enumeration (my P1/P2/P3-style core tooling).
B5. **His Lean framework (github FragileTech/hypostructure)**: 135/180 per his Aug note —
    check current count & whether the framework's kernel binding is honest (axioms list).

## Interim verdict (this session, round 28)

Nothing refuted so far; two finite items verified exactly; one architecture style-check
passed. The proof stands or falls at B1 (replacement completeness) and B2 (entropy
accounting). IF IT IS TRUE, #64 IS SOLVED and this session's goal's math-part completes
via verification; IF B1 BREAKS, my five-walls map gains a sixth confirmed no-go region.
Either outcome is deliverable. This audit is a multi-round project: log kept current.

## B1 PARTIAL PASS (round 29): replacement lemma logic verified line-by-line

Verified: (i) G' = X'⊕_T Y keeps δ≥3 (fiber degree condition + internal deg ≥3 hypothesis) ✓;
(ii) CLEANNESS DIRECTION: X' ⪯_T X (contexts-obstructed inclusion) + Y unobstructed by X
(G clean) ⟹ Y unobstructed by X' — RIGHT direction, no hidden reversal ✓; (iii) minimality
application valid ✓. **The engine is mathematically well-formed — my five walls do NOT
apply to response-complete replacement (honest update to W-scope).**
BUT the whole construction stands or falls on ONE hidden quantifier: R(X) = "local target
response coordinates" must capture SIMULTANEOUS MULTI-PATH disjointness (a context can demand
3 internally-disjoint X-paths whose lengths sum to 2^k — pairwise-complete response does NOT
imply triple-complete; this is the classic trap of boundary-reduction proofs). His
"obstruction rank / rank-forcing / entropy" sections (l.8700+, the LAST to audit) are exactly
where this must be discharged — and exactly where his own Lean count stops (135/180).
**Audit state: B1-logic PASS; B1-coordinate-completeness = THE remaining crown-or-kill item
(B2 in priority now).**

## Round 30: cold-branch architecture + no self-admitted gaps

Cold branch (nodes 145–157): explicit three-way trichotomy with every route DISCHARGED
(hit / target-defect / handoff-ledger / compression), stated "no terminal residual" —
grep for TODO/gap-admissions: NONE (23 word-hits are ordinary usage). The working paper
is COMPLETE AS A DOCUMENT. Mathematical fate rests on: W₂-generated obstruction rank vs
full simultaneous-disjointness state completeness (my B1 caveat) — the last deep item,
reducible only by reading lem:cold-bounded-germ-trichotomy + thm:cold-branch-quantitative-
closure (~l.7300 region) against my K3-classification (their finite tables MUST contain
exactly my P1/P2/P3 cores at depth 8 — a machine-testable consistency: NEXT ROUND).

## Round 31: node [167] flagged as THE ±1-wall contact point

Dependency-table row for [167] (lem:two-strand-check, backed by their
Graph/TwoStrandEnumeration.lean): "symmetric strand pair closes cycles 2ℓ and ℓ+d; one has
power-of-two length WHEN EITHER VALUE IS" — as phrased in the TABLE this is conditional;
whether the lemma body FORCES "either is a power" (extra structure) or smuggles it is
precisely where MY W1 (±1/±2-consecutive lengths never forced dyadic) bites. The pair
{2ℓ, ℓ+d} is exactly the consecutive-ish duo W1 says can dodge powers jointly.
**NEXT (r32): read lem:two-strand-check BODY (~search line of \begin{lemma} two-strand):
if the body proves a third closing length or a parity rigidity forcing dyadic ∈ {2ℓ,ℓ+d},
it's legit and W1 gets a documented exception (valuable!); if the body assumes it, that is
the proof's kill-line, reported to the world.** Also pending: their TwoStrandEnumeration.lean
is public — cross-check its enumeration bounds against my K3 machine data (both cover the
same symmetric-core geometry at small size; any discrepancy = bug in ONE of us).

## Round 33: TWO-STRAND VERDICT — sound-as-stated; W1 BYPASSED not broken; fate = counting chain

Lemma body read: pair closes {ℓ+d, 2ℓ} (+far-arc outside its support — consistent); hit when
either dyadic; SURVIVORS (non-power ℓ, ℓ+d) are NOT force-closed here — they're ROUTED to the
endpoint/stub-charging counting (node [168]+), which is architecturally legitimate: my W1
forbids forcing powers via additive rigidity; they never force — they exhaust via
"power-hit OR counting-impossible". Locally SOUND; 96/533 consistent with convention-tolerant
recount. CONSEQUENCE: the ENTIRE burden of the claimed proof migrates to the counting/
compression ledgers (entropy comparisons, exact collision, cold-charging) — exactly the
~45 nodes their Lean has NOT yet verified. Crown-or-kill re-scoped: read (or await) their
entropy-bound formalization; no further finite-table cross-checks can decide the matter.

## ROUND 38 VERDICT (major): their own red-team files define the true state

Fetched: exact-current-boundary.md (78 L, 43 subtypes table, 16 bounded n<N₀=2^235),
lean-vs-paper-discrepancies.md (711 L!), structural-accounting reports (10 files),
repair_and_closure.md (their benchmark methodology). **The formalized artifact is a
REDUCTION theorem: #64 ⟸ exclusion of 43 residual subtypes, each an ~90-150-fact ledger
whose 'open proposition' NO LEDGER FACT DECIDES (their words).** The lean-vs-paper
discrepancy file's existence alone shows the paper's claimed closures do NOT transfer
verbatim to the formal ledger. AUDIT CONCLUSION: the "full proof" claim is, by its own
internal evidence, an OPEN REDUCTION (43 named local obligations) — crown deferred,
kill unproven, honest authors (they say so on every page). My earlier architecture audit
(33: W1 legitimately bypassed; counting chain = burden) CONFIRMED BY THEIR OWN LEDGER:
the burden sits exactly where I located it. World-state: #64 OPEN; D-B program = the most
advanced public attack, 43 obstacles named. My assets re-aimed: K3/CHAIN-TILE/RIGID tables
are direct attack instruments for the *Fails subtypes' local pattern questions (their
[144a] same-label pairs ARE my core geometry at window-13 scale).

## ROUND 85 — DECISIVE EXTERNAL FINDING: public counterexample to Lemma 7.37(a), author conceded

From /forum/proof-claims/212/comments (mesa, 2026-08-21; guillemdb reply same thread):
- **Refutation content** (reviewer "mesa", found via GPT-5.6-Sol): the arithmetic data of
  Lemma 7.36 with g=16, u=1, L=16m+1>8, R={0..12} ⊆ Z/16 permits a central spectrum
  S = {L+r+16t} entirely in classes 1..13 mod 16; powers of two with k≥4 are ≡0 mod 16 and
  k<4 gives 2^k ≤ 8 < L ⟹ S ∩ {2^k} = ∅ ⟹ the "doubling orbit meets R mod odd part" premise
  of Lemma 7.37(a) does NOT imply the power-of-two hit; the reduction to u discards the
  necessary congruence L+r ≡ 0 (mod 2^a).
- **Author concession**: guillemdb replies "Yes, thanks for finding that out!" and adds that
  nodes 168–180 were only lightly reviewed and "it's possible that this is not the only error
  hiding in that region."
- **Audit status update**: my earlier "7 corroborations, 0 refutations" was about the parts I
  verified; the public review now pins ONE CONFIRMED substantive hole at Lemma 7.37(a) inside
  the entropy/discharge arithmetic — exactly the counting-chain burden my r33/r59 audit
  identified as the crown-or-kill locus. The full-proof claim now stands REFUTED-AS-WRITTEN
  (repairable in principle — the hole is local — but as of 2026-12-15 the paper is NOT correct
  at 7.37(a), author agrees). #64 remains OPEN; Temeller partial untouched; my P6 untouched.

## Round 103: third subsystem certification — [54] numeric core non-decisive
Free-integer model over the publicly stated [54] inequalities (all-cold entropy residual
RS·2^{rate·sp}·2^F ≤ B, unrealized B < 2^{bP·p}, realized arm 2^{bP·p} ≤ B): both arms
satisfiable (2.68e7 realized-side / 4.17e6 unrealized-side instances within bounds). Verdict
wording per r59 discipline: **subsystem does not decide** — this does NOT prove the residual
open (127-fact ledger may) but shows the published inequality core alone can't close it.
Mechanical tally now: [172a], Route8-core, [54]-core all non-decisive at the numeric layer;
zero discrepancies against the authors' own "open" labeling across three independent probes.

## CAMPAIGN CLOSE (round 116): D-B analysis final verdict
From 7 corroborations (pre-hole) → public refutation of 7.37(a) independently re-verified
→ self-discovery of the SAME defect at node [180] → complete census (2 defect sites of 6
odd-part usages) → exact repair (2-adic + odd-part criterion, machine-exact on full small
search) → danger map (avoid requires v₂≥3 or orbit-sparse u: u=2^m−1 infinite family) →
coverage-completeness proof of the patched dichotomy. Net contribution to the world: a
paste-ready repair issue (audit/ISSUE-DRAFT-db-repair.md) naming both sites with the exact
replacement criterion and downstream scope. Net contribution to us: confirmation that the
entropy/discharge arithmetic — the burden locus our r33/r59 audit predicted — is precisely
where the strongest attack breaks, and that our walls (W1/W3/W5) cover the territory its
repair must re-cross. #64 stands OPEN. Phase closed; assets current.

## ROUND 131 — AUTHOR'S OWN REPAIR PLAN CONFIRMED, AND IT MATCHES OUR PATCH
guillemdb's reply (21 Aug): "I will fix Lemma 7.37 by keeping the FULL MODULUS g throughout
and splitting the resulting failures explicitly. (1) Full-(g) hit... (2) Small modulus 1≤g≤12:
the thirteen offsets overlap all residue classes..."
Our patch (r87) derived EXACTLY this: hit iff 2^k ≡ L+r (mod g) [full modulus — his "keep g
throughout" ≡ our condition (i)&(ii) combined], and our danger map (r92) refines his case-(2)
claim: thirteen consecutive offsets meet EVERY residue class mod g whenever g ≤ 13 — his
"1≤g≤12" threshold is right (13 offsets cover 0..12 mod 12 = all classes ✓; even g=13 covers
all too via offset 12 ≡ -1... wait: {L..L+12} mod 13 = ALL classes ⟹ includes the power class
⟹ g≤13 fully safe; our map flagged avoidances only at 2^a≥16 ⟺ g≥16 for pure powers ✓ consistent).
CONVERGENCE: author's fix ≈ our biconditional (his route: keep g; ours: split (i)+(ii)).
This is independent confirmation from the source that our diagnosis AND repair direction are
correct — the strongest external validation of this session's audit work.
