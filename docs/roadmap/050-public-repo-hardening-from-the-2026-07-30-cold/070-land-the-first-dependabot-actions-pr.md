- [x] **Land Dependabot's first actions PR (#1), five major bumps.** Queued
      2026-12-20 by the run that closed `050/010`. Dependabot's first run
      proposes `actions/checkout` 4.4.0 → 7.0.1, `actions/setup-python` 5.6.0
      → 7.1.0, `actions/attest-build-provenance` 2.4.0 → 4.2.2,
      `actions/upload-artifact` 4.6.2 → 7.0.2 and
      `softprops/action-gh-release` 2.6.2 → 3.0.6, SHA-pinned. CI's full
      matrix and the floor are green on it. **Why not merged on sight:** two
      of the five sit in the release job's signing and publishing steps, which
      run only on a tag push, so CI and a dry run never execute them. **Done
      when** each major's breaking changes are read against how
      `release.yml` uses it (inputs, outputs such as `bundle-path`, runner
      Node version), any needed edit is made on the PR's branch, a
      `workflow_dispatch` dry run on the PR's head is green, and the PR is
      merged; or it is closed with the reason recorded here.
    - **Claimed 2026-12-20-1514 UTC** (claimed 2026-12-20-1514, wt: detached worktree
      `work-rpi-1-1502`), session `e57c639e-2c45-419d-865e-6cdc06f7cff6`.
    - **2026-12-20, done; merged as PR #1 (squash).** Read each major's
      release notes from v4/v5/v2 up: the breaking changes are the move to
      the Node 24 runtime (runner 2.327.1 or newer; GitHub-hosted runners
      qualify), ESM rebuilds, checkout persisting credentials to a separate
      file (v6) and refusing fork PRs under `pull_request_target` and
      `workflow_run` (v7), setup-python dropping its `pip-install` input
      (v7), upload-artifact's opt-in unzipped uploads (v7), and
      attest-build-provenance becoming a composite wrapper over
      `actions/attest` (v4). None touches what these workflows use. Read at
      the pinned SHAs: `subject-path` and the `bundle-path` output are still
      there (`bundle-path` passes through from `actions/attest` v4.2.1, itself
      SHA-pinned), and so are `files`, `generate_release_notes` and
      `fail_on_unmatched_files`. Each Dependabot SHA matched `git ls-remote`
      on its release tag in full. **Verified:** CI's full matrix (py3.8 on
      ubuntu-22.04 included) and the floor green on the PR, and a
      `workflow_dispatch` dry run on the PR head green (checkout,
      setup-python, build, SBOM, upload-artifact). 🚩 **Residual:** attest and
      publish run only on a tag push, so the next tag (`040/030`) is their
      first real run. A failure there publishes nothing, because the release
      step is last, and is fixed by editing and re-running.
      review: not warranted — interface read at the pinned SHAs and exercised
      by the dry run where a dry run can reach.
