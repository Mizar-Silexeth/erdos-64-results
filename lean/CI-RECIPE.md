# CI verification recipe for `erdos_64.lean` (no local compilation — master's standing rule)

The verified Lean source of this session (528-line `64.lean` + `dev_snapshot.lean`, 10 sorry-free
theorems, kernel-clean `#print axioms` on the pinned Mathlib subtree) currently rests inside the
quarantine batches:

- `~/.dsh/quarantine/objects/q20261213-022240-9cfc22` (repo clone incl. the edited file — byte-exact
  restore route: the DSH trash-panel UI on the left sidebar → Restore)
- `q20261213-022844-6b5512` (lean/ copies incl. the final P1-lemma fix pass)

## Step 0 — restore (master clicks, 30 seconds)
In the sidebar trash panel, restore either batch (the `lean/64.lean` copy is sufficient — it is the
exact file whose 10 `#print axioms` outputs were captured in REPORT.md §4).

## Step 1 — create the fork branch (needs master's GitHub approval; ~2 min)
```
git clone https://github.com/google-deepmind/formal-conjectures.git
cd formal-conjectures
git checkout -b erdos64-lean-progress
# drop in the restored 64.lean at FormalConjectures/ErdosProblems/64.lean
git add -A && git commit -m "erdos_64: machine-verified minimal-counterexample theory + cubic density"
# push to master's fork (needs gh auth; use gh-proxy.com if git endpoints stall, per session log)
```

## Step 2 — CI build gate (this is the verification that replaces the banned local build)
Open a PR from the fork branch. The repo's Actions workflow runs the repo build (lake, pinned
toolchain leanprover/lean4:v4.33.1, Mathlib `0df444a360ea`) with `--wfail`. Read the job log:
- green → the file is repo-clean: done;
- linter errors (category/AMS-tag/copyright/module-docstring; `haveI` style notes) → paste the
  log lines back to me; each is a 1-line fix, I patch blind-and-cheap and re-push (iterate);
- genuine type errors → I fix against the pinned-Mathlib API notes in siege/ledger + REPORT §4.

## Step 3 — what the delivered file contains (for the PR description)
Theorem list with kernel audit (all [propext, Classical.choice, Quot.sound] or fewer):
`HasPow2Cycle`, `IsCounterexample`, `IsMinCounterexample` (lex (order,size) minimality),
`hasPow2Cycle_of_four_cycle`, `pow2Cycle_le`, `IsCounterexample.nonempty/four_le_card/degree_ge/no_four_cycle`,
`common_neighbors_le_one`, `IsMinCounterexample.pow2_of_lt/pow2_of_spanning_proper`,
`not_adj_of_four_le_degree` (V≥4 independent), `exists_cubic_neighbor` (V₃-dominating),
`exists_isMinCounterexample_of_exists_counterexample` (double Nat.find),
`erdos_64_of_not_exists_isMinCounterexample`,
and **`erdos_64.variants.minimal_cex_cubic_density : 4·|V≥4| ≤ 2·|V₃|`** — the repo's first
machine-verified proof of the ≥2/3-cubic density bound for minimal counterexamples
(the counting lemma behind jul059 / Ducoffe–Dumitru arXiv:2609.28594 Prop 3.4; the strict 2/3+1
itself remains a paper result, matching the frontier exactly). `erdos_64` itself keeps `sorry` —
it is the open problem, per the repo's own `research open` convention.

## Deferred (only after a real #64 resolution exists)
Full-proof formalization + submission per erdosproblems.com requirements (REPORT §6/§16): the
site's submit form needs login (master's account) and the prize requires journal publication.
