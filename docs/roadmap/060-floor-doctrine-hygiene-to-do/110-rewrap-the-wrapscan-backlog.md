- [ ] **Rewrap the wrapscan backlog to 85 columns — a cheap tidy, a few files
      at a time.** Queued 2026-10-27 from Mike's ruling on `060/030` (85 for
      new writing, history exempt). Do **not** mass-rewrap in one pass. Take a
      file whenever it is open for other work.
      - **The backlog: 108 flagged lines.** `docs/ARCHITECTURE.md` 41,
        `MODEL-ECONOMICS.md` 27, `docs/roadmap/README.md` 8, the `050`
        narrative 5, and one first line in each of 27 board items.
        `MODEL-ECONOMICS.md` is due for a rewrite on `060/050`, so leave it
        to that.
      - **Done when** `wrapscan` reports 0. Then drop the `advisory` entry from
        `.atelier-floor.json`, so wrapscan is enforced again. Its `review-by`
        is 2026-12-31.
      - 🚩 **What "checked" does not reach.** wrapscan reads only `docs/` by
        default, so the root docs (`README.md`, `CLAUDE.md`, `CONTRIBUTING.md`,
        `SD_CARDS.md`, `SECURITY.md`; 259 raw over-width lines) are not
        checked at all. It also skips board-item body lines, which are indented
        6 columns, as if they were code (RB8 on `060/090`). So the board is
        checked on first lines only. Widening either is a scope choice to
        put to Mike, not part of this tidy.
    - **2026-12-20: 98 → 62.** A work run (session
      `e57c639e-2c45-419d-865e-6cdc06f7cff6`) took only the files it had open
      for other work, as the ruling says: the `060/050` rewrite (the old
      `MODEL-ECONOMICS.md` lines are gone), `docs/roadmap/README.md` (6 → 0),
      the `050` narrative (5 → 0), and the first lines of `050/010`, `050/030`,
      `050/050`, `060/010`, `060/040` and `060/070`. Each change is whitespace
      only (`git diff -w --word-diff` shows no word changed, apart from one
      sentence moving past a marker comment). Left: `docs/ARCHITECTURE.md`
      41, and the first lines of 21 board items. What the `review-by` date
      does, read in atelier's floor tool, its help for `advisory`, at
      `c8ad7c62`: a passed date shows **red on the floor line and the fleet
      board**, with the days it has stood, and **blocks nothing**. So
      2026-12-31 makes the debt loud, not the commits fail. The claim is
      released.
    - **2026-12-20, later: 60 → 19.** `docs/ARCHITECTURE.md` was open for
      other work (its `bench.py` row and testing section owed the new
      `--direct` path, and its "~3 s" suite time was stale), so it was
      rewrapped in the same commit (41 → 0). The prose was reflowed by script,
      and `git diff -w --word-diff` shows only that commit's three content
      edits as word changes. Two more item first lines went the same way
      earlier (`060/060`, `060/090`). Left: the first lines of 19 board
      items, each to take when its item is next open.

