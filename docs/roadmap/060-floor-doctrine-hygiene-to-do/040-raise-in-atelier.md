- [x] **Raise in atelier.** The floor's ci plane invokes leakscan without
      `--require-terms`, so every child run
      reports "cover not guaranteed"; the fix belongs in atelier's registry, not here.
    - **Claimed 2026-12-20-1512 UTC** (claimed 2026-12-20-1512, wt: detached worktree
      `work-rpi-1-1502`), session `e57c639e-2c45-419d-865e-6cdc06f7cff6`.
    - **2026-12-20: closed, superseded; nothing to raise.** atelier settled
      this itself. Its floor registry (`tools/floor.py`, the `leakscan`
      entry, read at `c8ad7c62`) runs the hook plane with `--require-terms`
      and the ci plane without it, on purpose: the term list is private and
      lives outside every repo, so a CI runner cannot hold one. The report
      changed to match. This repo's `floor` run on `main` (2026-12-20)
      prints *"no local term list found — scanned STRUCTURAL patterns only.
      Expected on a CI runner, which holds no list by design (the hook plane
      runs with --require-terms and carries the full cover"*, not a bare
      "cover not guaranteed". The full cover is on the commit hook, which
      this repo's clones run.
