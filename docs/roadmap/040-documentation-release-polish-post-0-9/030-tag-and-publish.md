- [ ] 🎯 **Tag and publish.** ◑ Release plumbing shipped: `.github/workflows/release.yml` triggers on a `v*` tag,
      checks the tag matches `__version__`, builds the sdist + wheel, generates the SBOM, and publishes a GitHub
      Release with all three attached (`workflow_dispatch` gives a no-publish dry run). Version is set to **0.9.1**
      and the CHANGELOG `[0.9.1]` section is ready. **Remaining (your call):** actually push the first tag
      (`git tag v0.9.1 && git push origin v0.9.1`), and decide whether to also publish to PyPI (would make
      `pipx install rpi-sdinfo` work without the git URL) — the PyPI push is deliberately *not* automated, gated on
      the "safe to share" review. ✅ **That review is now done and the gate is clear**
      ([ADR 0009](../../../docs/decisions/0009-publish-safety-review.md), 2026-07-29): verdict SAFE TO PUBLISH — leakscan
      11 → 0, secretscan 0 with proven cover, all 63 commits of history scanned clean, licence and attribution
      sound. So PyPI is unblocked on safety grounds; publishing remains your call.
    - 🚩 **2026-12-20: the tag command above is stale; do not run it as
      written.** Found by a work run (session
      `e57c639e-2c45-419d-865e-6cdc06f7cff6`), checked against `main`:
      `__version__` is still `0.9.1` (set 2026-07-08), and the man page's
      `.TH` says 0.9.1 too, but `CHANGELOG.md`'s `[Unreleased]` holds 16
      entries since then (Security, Fixed, Changed, Added: the publish-safety
      review, release signing, the brand-set signal, the SHA-pinned actions,
      `--direct`, and more). `release.yml` requires the tag to equal
      `__version__`, so `git tag v0.9.1` today would publish current `main`
      labelled 0.9.1, under a `[0.9.1]` section that lists none of that
      work. Also: the repo has **no tags at all**, so the `[0.9.0]` and
      `[Unreleased]` compare links at the foot of the CHANGELOG point at a
      `v0.9.0` that does not exist.
    - 🎯 **The ask, updated.** Before the first tag, pick the version this
      release carries. **Recommendation: 0.10.0**, because `[Unreleased]`
      adds features (`--direct`, the brand-set signal, signed releases),
      which semver puts in a minor bump. 0.9.2 would understate it, and 1.0
      is gated on the Pi run (`010/010`). Once the number is chosen, the
      prep is mechanical and a session can do it without asking again:
      bump `__version__` and the man page's `.TH`, move `[Unreleased]` into
      a dated section, fix the foot links (and decide whether to tag the
      historical `v0.9.0`/`v0.9.1` commits or drop those links). Then the tag
      push and PyPI stay your call, as above.

