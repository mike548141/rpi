- [x] **Supply-chain: SHA-pin the workflow actions.** `release.yml` runs a
      third-party action by mutable tag inside
      the job holding `contents: write` + `id-token: write` — the credentials that sign the provenance attestations.
      Pin every `uses:` to a full commit SHA and enable Dependabot (`github-actions` ecosystem) to keep pins fresh;
      consider tightening the allowed-actions policy from "all" at the same time.
    - **2026-12-20, done** (headless work run, session
      `e57c639e-2c45-419d-865e-6cdc06f7cff6`; started without a claim, a slip
      recorded in its session file). Every third-party `uses:` in `ci.yml` and
      `release.yml` is pinned to a full commit SHA, its release tag in a
      trailing comment, and `release.yml` says why above its job. Each SHA is
      the commit the major tag pointed at on 2026-12-20, read twice (the GitHub
      commits API on the major tag, and `git ls-remote` on the exact release
      tag, annotated tags dereferenced), and the two agreed in full: so the
      pinning changed no behaviour. `.github/dependabot.yml` asks for weekly
      grouped bumps of the `github-actions` ecosystem. The floor's call to
      atelier's reusable workflow stays at `@main` on purpose (ADR 0008).
      **Verified** at the commit that pinned them: `CI` and `floor` green on
      the push, and a `release.yml` dry run (`workflow_dispatch` on `main`:
      checkout, setup-python, build, SBOM, upload-artifact; the attest and
      publish steps run only on a tag) green. Dependabot's first run succeeded
      and opened PR #1, five major bumps; landing it is `050/070`.
      **Not done here:** the item's "consider tightening the allowed-actions
      policy" is a GitHub settings change, which this run was told not to
      make. It sits with `050/050`'s settings.
      review: not warranted — each pin is the same commit its tag named, shown
      by two lookups compared in full, and the pinned workflows ran green.
