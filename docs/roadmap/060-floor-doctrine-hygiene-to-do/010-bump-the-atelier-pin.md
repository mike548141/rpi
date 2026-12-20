- [x] **Bump the atelier pin.** Done 2026-07-30: `9e7e031` → `e45549a`. The drift
      also exposed that this repo's
      inlined floor was never the canonical seven bullets — concurrency, session rhythm and estate resources were
      all missing, a pre-existing retrofit gap nothing was watching (stampscan, the scanner built to catch exactly
      this, is deliberately unwired). Detail in `docs/sessions/2026-07-29-1238-pin-bump-e45549a.md`.
    - **2026-08-17**: `e45549a` → `2428fdf` → `0af3006`, twice in one session — atelier landed 28 further commits
      while the board split was being built, three of them touching `docs/method/`. Two retrofits followed, both
      of the same class the 2026-07-30 bump found: the **Three Laws were removed from the house apex**
      (2026-08-15), with the principal's absolute authority and the re-brief-before-an-irreversible-action rule
      standing in their place; and the **channel** landed as a concurrency primitive, widening the canonical
      concurrency bullet. The inlined floor is now byte-identical to
      `../atelier/docs/method/PROPAGATION.md`'s canonical block apart from the pin SHA and one local addition
      (the close's all-clear carries the *pushed* floor run's result). Still nothing mechanical watching this —
      stampscan remains unwired, so each bump's retrofit is found by hand or not at all.
      review: none queued when this landed (RB12 on `060/090`, added 2026-12-20). The
      board-split cold pass, `060/070`, was widened to cover this re-stamp on 2026-10-03,
      47 days later, and ran 2026-10-17 (PASS-WITH-FINDINGS, 0 MAJOR).
    - **2026-10-26**: `0af3006` → `0a2b7a7` — 921 atelier commits, 18 files changed under `docs/method/`
      (1,580 lines added, 132 removed), all read in full. A headless doctrine catch-up session (id
      `b5fafd75-83f2-46d3-9a16-bf299fa05fd6`, Opus 5.5) did it on the principal's instruction. What it moved here:
      the inlined floor is **re-stamped word for word** from `PROPAGATION.md`'s `floor` region and wrapped in
      `stamp:begin`/`stamp:end` markers. That is the principal's 2026-09-19 ruling (*"Floor copy verbatim"*):
      a child's floor copy is never compressed or narrowed. So this repo's three in-block differences left the
      block. The *pushed*-floor-run sentence and the "a push is publication" warning now sit beneath it as
      local additions. The *Estate resources* bullet is back to the canonical conditional, which settles RB2
      on `090`. Canon itself grew from seven bullets to nine: **asking**, and **doctrine problems point up**.
      Concurrency now says read `git status` before the pull and the whole staged index (`git diff --cached`).
      Drift is now measured against `origin/main` after a fetch. Hand-check: 0 drift lines, three
      placeholder fills, no residual placeholders. `stampscan` still cannot pass a child (it cannot resolve
      the `source=` path from a child's root; atelier's open ST3). Cold pass queued at
      [`060/100`](100-cold-pass-owed-the-0a2b7a7-floor-restamp.md).
      review: queued — `060/100` (a retrofit of a stamped copy lands with its own pointer; RB12's counsel)
    - **2026-11-13**: `0a2b7a7` → `2a6d7a4` — 340 atelier commits. Done by a headless
      Opus 5.5 session dispatched by an estate health sweep (orchestrator session
      `e820bff5`). **Read in full:** the `docs/method/PROPAGATION.md` diff <!-- pathscan:allow:missing-path: atelier-relative path, a sibling repo -->
      `0a2b7a7..2a6d7a4` (820 lines), which holds the `floor` region. **Taken from a
      digest, not read line by line:** the rest of the `docs/method` and template <!-- pathscan:allow:missing-path: atelier-relative path, a sibling repo -->
      delta, summarised by a read-only research session that read every hunk of it.
      The floor is re-stamped word for word from the region at `2a6d7a4`, with the
      same four fills. What moved in it: bulk deletion from a record store is now a
      confirm stop; the informed confirmation is "the full account `00-APEX.md`
      owes"; the *Asking* bullet adds the no-device case and "any other
      consideration"; *Concurrency* opens with `cclive` and says "where the branch
      has an upstream"; *Doctrine problems point up* says class only; the drift check
      is now `fetch -q && … log` (a fetch error is no result); *Estate resources*
      drops "never by name" for "named, contents by type only". **Verified:**
      `pins.py --child` reads `current` and `✓ identical`. `pins.py` now does the
      comparison this item used to do by hand, which bears on `060/100`'s FS1.
      Beneath the block, the session-log read step gains the cold-reviewer clause
      (REVIEW.md rule 2). No `Pending upstream:` lines exist to sweep. No cold pass
      is queued for this re-stamp: the question the last one asked first (is the copy
      word for word?) is now answered by a tool, and whether a verbatim re-stamp
      still earns a Fable pass is put to the principal in the sweep's report rather
      than decided here.
    - **2026-12-06**: `2a6d7a4` → `b2736be1` — 935 atelier commits. Done by a
      headless Opus 5.5 session dispatched by a fleet health sweep (orchestrator
      session `5ceec9c9-eac7-4d35-aa68-e121417128cf`). **Read in full:** the
      `docs/method/PROPAGATION.md` diff `2a6d7a4..b2736be1` (178 lines), which <!-- pathscan:allow:missing-path: atelier-relative path, a sibling repo -->
      holds the `floor` region. **Taken from a digest, not read line by line:**
      the rest of the `docs/method` and template delta to `b545548`, written by a
      read-only atelier session that read every hunk except the census records;
      `git diff --stat b545548..b2736be1` over `docs/method`, the templates and
      `tools` is empty, so the digest covers the whole bump. The floor is
      re-stamped word for word from the region at `b2736be1`. What moved in it:
      the `<owner/repo>` slot became `<visibility check>`, filled with the same
      `gh repo view` line; *Asking* now puts the account as text and the choice on
      the device in the same turn; a hand-up branch is `report-<subject>-<HHMM>`;
      the drift check finds atelier through `hooks.atelierTools`, so it runs from a
      worktree; *Estate resources* says facts learned elsewhere go up to the root.
      The old block held no local history, so nothing moved out of it. Beneath the
      block: the bump line now names `pins.py --floor` (stampscan's "not wired for
      children" stopped being true on 2026-11-27); `.atelier-floor.json` declares
      `"visibility": "public"`, so the floor checks it against GitHub and the
      public-only personal-data scan is in scope (its finding is `060/120`);
      `docs/MODEL-ECONOMICS.md` drops "One task per session" for the house's "Stay
      in one line of work". **Verified:** `pins.py` reads `current` and
      `✓ identical`; `pins.py --floor --child .` exits 0.
      review: not warranted — the copy's one question (is it word for word?) is
      answered by `pins.py --floor`, and the floor's `visibility` check covers the
      new key; the text beneath the block changed by two sentences, each logged
      here and on `060/100`. Whether a verbatim re-stamp earns a pass at all is
      still the question put to the principal on the `2a6d7a4` bump.
    - **2026-12-11**: `b2736be1` → `903991f0`: 51 atelier commits. Done by a
      headless Opus 5.5 session dispatched by a fleet health sweep (orchestrator
      session `e2724741-ba30-48b8-8037-2ab328f7a281`). **Read in full:**
      `git diff b2736be1 903991f0 -- docs/method/PROPAGATION.md`, which is
      empty: the `floor` region, and the whole file, did not move. **Taken
      from a digest, not read line by line:** the rest of the delta to
      `eef26cc` (written by a read-only atelier session that read every
      doctrine and template hunk; no change to the templates, `floor.yml`, the
      floor registry or the sample hooks), and the two commits past it, whose
      subjects show a review brief and a session record (no doctrine). The
      copy is byte-identical; only the pin and the drift-check SHA changed.
      Beneath the block, the digest's stale-restatement greps (CI waits by
      `gh run list -c` or `timeout`, the background-polling line, cut-file
      cites, the retired session index, seal and instrument-count wording)
      find nothing live; `docs/SESSIONS*.md` and `docs/ROADMAP-DONE.md` are
      already gone. **Verified:** `pins.py` reads `current` and `✓ identical`;
      `pins.py --floor --child .` exits 0; `floor.py --plane ci` exits 0.
      review: not warranted, for the same reason as the 2026-12-06 bump: the
      copy is checked word for word by `pins.py --floor`.
    - **2026-12-20**: `903991f0` → `c8ad7c62`: 328 atelier commits. Done by a
      headless Opus 5.5 work run (session `e57c639e-2c45-419d-865e-6cdc06f7cff6`),
      because `ccopen` reported the floor had moved. **Read in full:** `git diff
      903991f0 c8ad7c62 -- docs/method/PROPAGATION.md`. The `floor` region gained
      one sentence in *Estate resources* (before asking the principal to do
      something at a provider by hand, look in the root for a credential or a
      way to mint one; asking instead is an exception, recorded with its
      reason), re-copied word for word. The plugin-install variant of *Source &
      drift* also gained a line; it does not apply here. **Skimmed, not read
      line by line:** the `docs/method/` hunks of `RECORD.md`, `PRINCIPLES.md`,
      `TOOLBOX.md`, `README.md`, `DATA-PROTECTION.md`, `CONCURRENCY.md` and
      `GUARDS.md`. Nothing in them is restated in this repo's text beneath the
      block. `ECONOMICS.md` was read for `060/050` in the sections that file
      restated (*Match the model to the job*, *Session hygiene*, the foot),
      not every line. atelier's reusable
      `floor.yml` changed too (the pin is resolved as a whole commit, and a ref
      named like the pin is refused). This repo calls it at `@main`, so the
      change arrives with no edit here. **Verified:** `pins.py` reads `current`
      and `✓ identical`; `pins.py --floor --child .` exits 0.
      review: not warranted, for the same reason as the 2026-12-06 bump: the
      copy is checked word for word by `pins.py --floor`.
