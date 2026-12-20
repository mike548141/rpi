- [x] **Declare this repo's `pathscan` source root once atelier ships the
      setting** — queued here from atelier on Mike's ruling, 2026-09-19
      (atelier board `320/010`): *"The declared per repo option but we make
      those repos add them by putting the work on their boards"*.
      This repo keeps its code under `src/rpi_sdinfo/`, and prose naturally names
      modules relative to it (`sub/module.py`). `pathscan` resolves only from <!-- pathscan:allow:missing-path: an illustrative path, not a file -->
      the repo root, the file's own folder and `docs/`, so those references
      show as missing — false warnings. Atelier is adding a per-repo list of
      extra resolution roots in `.atelier-floor.json`.
      **Blocked on:** atelier `320/010` part (1) landing, then a pin bump here.
      **Then:** add `src/rpi_sdinfo` as this repo's declared root, run `pathscan` and
      record the before/after warning counts in this item.
      Atelier is also weighing whether `pathscan` should block rather than warn
      (`320/310`), so clearing this repo's residue first matters.
    - **Claimed 2026-12-20-1517 UTC** (claimed 2026-12-20-1517, wt: detached worktree
      `work-rpi-1-1502`), session `e57c639e-2c45-419d-865e-6cdc06f7cff6`.
    - **2026-12-20, done.** atelier `320/010` part (1) shipped, and this
      repo's pin (`c8ad7c62`) includes it: `pathscan` reads `roots.pathscan`
      from `.atelier-floor.json`. Declared `src/rpi_sdinfo` there, with its
      `why`. **Before/after, measured with `pathscan --json`:** 1 finding
      before and 1 after (`060/120`'s title naming the file it owes), 6
      suppressed by allow-marker in both, 48 path references checked in
      both. The declaration resolves nothing today. The `src/`-relative
      references this item was filed over were cleared earlier, by the
      2026-12-11 sweep's markers and by later rewording, so no marker became
      removable. It now guards future prose that names a module the way
      this layout invites. `floor.py --plane ci` exits 0 with the new key.
      review: not warranted — a one-key config declaration, checked by the
      scanner that reads it.
