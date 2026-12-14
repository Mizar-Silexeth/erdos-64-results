# Lean CI pipeline for Mathlib projects — 10-failure checklist (learned the hard way, 2026-12)

If you must verify Lean code WITHOUT local builds (slow machine / banned), GitHub Actions works,
but these are the ten gates, in order, each of which bit this session:

1. `lean-action` discovers the toolchain ONLY at the REPO ROOT: keep `lean-toolchain` there, not in a subdir.
2. `lean-action` runs `lake` commands at the ROOT too: the lake project (lakefile + manifests) must be at the repo root.
3. `lake exe cache get` (mathlib cache) fails when `lake-manifest.json` is missing — you must COMMIT a manifest.
4. You cannot generate the manifest locally without lake; take it from an existing ecosystem repo with the same pins
   (e.g. `mathlib4@vX.Y.Z/lake-manifest.json`), which leads to 5.
5. The mathlib-side manifest contains only mathlib's TRANSITIVE deps; your project's manifest must ALSO include the
   `mathlib` entry itself: {name:"mathlib", type:"git", url:..., rev:"<full 40-char tag sha>", inputRev:"vX.Y.Z"}.
6. lake (≥4.x) requires the `url` FIELD in every git manifest entry — the tag-sha alone is not enough; "property not found: url".
7. GitHub's `latest/download/<asset>` for elan has been flaky (404 → tar succeeds on empty stream → 127 on elan-init.sh);
   prefer lean-action (it manages toolchains) or pin the elan version and verify the asset name first.
8. `container: ghcr.io/leanprover/lean4:...` may fail at Initialize-containers (image pull blocked/slow) —
   runner + lean-action is the robust path.
9. lakefile `globs` naming non-existent module dirs fails with "no such file or directory (error code 2)" listing the
   missing dir — globs must match real directories only; trim to what exists.
10. Pushes over flaky TLS: if `netp`/proxy path throws SSL_ERROR_SYSCALL, retry direct `git push` (and vice versa);
    one of the two routes usually lands. Commit first, push retries are idempotent.

Working end-state discovered by this session: repo root holds lean-toolchain + lakefile + committed
lake-manifest (with url+rev fixed entries) + .github/workflows/build.yml = checkout + lean-action@v1
(use-mathlib-cache: "true"); `lake build` then runs on GitHub's compute with zero master-machine cost.
