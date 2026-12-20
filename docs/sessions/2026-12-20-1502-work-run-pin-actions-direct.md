# 2026-12-20 1502 UTC — Work run: pin bump, actions pinned, `--direct`

A headless Opus 5.5 work run (`/atelier:work run`), session
`e57c639e-2c45-419d-865e-6cdc06f7cff6`, dispatched by an orchestrating
session to spend the week's remaining budget on work that needs no answer
from the principal. It ran in a detached worktree from `origin/main`
(`ae94337`). No Fable and no review work. One Sonnet subagent built
`070/010`'s code; everything else was done inline.

## Opening

- `ccopen`: tree clean, 0 other live sessions or claims, CI green at the
  head. ❌ pin 328 commits behind with the floor moved; ⚠️ machine busy
  ("don't start; re-check in 30 min").
- The busy verdict met a brief that put load on the orchestrator, which had
  started this run with a load budget (2 subagents at most, suites niced and
  single-process). The run started anyway, mostly light edits, and filed the
  fork upward: atelier hand-up `320/1220`, [PR #172](https://github.com/mike548141/atelier/pull/172).

## What landed (all on `main`)

| Item | What |
| :-- | :-- |
| `060/010` | Pin `903991f0` → `c8ad7c62`; the floor gained one *Estate resources* sentence, re-copied word for word; `pins.py --floor` exit 0. |
| `050/010` ✅ | Every third-party `uses:` pinned to a full SHA, each read twice (the API and `git ls-remote`) and compared in full; Dependabot config for actions. CI, floor and a release dry run green. |
| `050/070` ✅ | New item, done: Dependabot PR #1 (five majors, all Node 24). Breaking changes read; inputs and outputs used checked at the pinned SHAs; dry run green on the PR head; merged. 🚩 Attest and publish first run on the next tag. |
| `060/050` ✅ | `docs/MODEL-ECONOMICS.md` → `docs/ECONOMICS.md`: billing table, prices, models and role mapping deleted; points up to atelier; keeps the no-Pi review fact and the re-measured read path. |
| `060/040` ✅ | Closed as settled upstream: atelier runs leakscan's CI plane without `--require-terms` by design, and the CI log says so. |
| `060/080` ✅ | `src/rpi_sdinfo` declared as pathscan's extra root. 1 finding before and after (nothing `src/`-relative is left to resolve). |
| `060/090` | Backlog RB3, RB4, RB5, RB8, RB9, RB10 and RB12 re-driven: `CONTRIBUTING.md` explains atelier and the index rebuild; `.pathscanignore` kept with a corrected reason (it is no longer inert); `060/060` holds the measured figures and the full transformation set; three shipped items' residuals cut into leaf items `020/040`, `020/050` and `020/060`; `040/040` closed. RB6, RB7 and RB11 stay the principal's. |
| `070/010` ⏳ | `--direct` in `rpi-sdbench` and `rpi-sdinfo`: O_DIRECT with mmap-aligned buffers on Linux, falling back with a stated reason. 11 new tests. CI's four Ubuntu jobs report 0 skips, so the real O_DIRECT test ran there. Pi run and review owed. |
| `060/110` | wrapscan 98 → 19, file by file as the ruling says (ECONOMICS rewrite, the roadmap legend, the `050` narrative, ARCHITECTURE, eight item first lines). Whitespace only, checked with `git diff -w --word-diff`. |
| `040/030` 🎯 | 🚩 The tag command in the ask is stale: the version is still 0.9.1 with 16 unreleased entries, and no tags exist. Recommendation recorded: 0.10.0. |
| `050/030` 🎯 | Released unbuilt: the file is only in the primary checkout, and the item pulls against `CLAUDE.md`'s keep-it-broad rule. Options recorded; recommendation: narrow only `rpi-sdverify`. |

Also: `ARCHITECTURE.md` and `CLAUDE.md` now give the suite time as ~10 s (it
measured 7–10 s in CI before today, not ~3 s).

## Slips

- `050/010` was started before it was claimed; the claim rule was followed
  for every item after it.
- The `060/010` log first said `ECONOMICS.md` was "read in full"; only the
  sections the old file restated were read. Corrected in the next commit.
- A path I wrote (`tools/floor.py` on `060/110`) tripped pathscan; reworded
  in the next commit.

## Checks

- Suite: 193 tests OK (1 skip, the Linux-only test), niced, at the head.
- CI at `8122a1f` (the last code change): `CI` and `floor` green; the full
  matrix, ruff "All checks passed!". The close's pushed-head result is in
  the run's final report.
- `pins.py --floor --child .` exit 0; `floor.py --plane ci` exit 0.

## Left as found or handed on

- Open for the principal: `040/030` (version and tag), `050/030`
  (allow-list), plus the asks already on the board (`030/030`, `050/060`,
  `060/090` RB6/RB7/RB11, `060/100`, `060/120`).
- Review owed, not briefed here because this run built it: `070/010`.
- Gated, not this run's to take: hardware (`010/010`, `020/040`,
  `020/050`), data (`020/060`, `030/040`), GitHub settings (`050/020`,
  `050/040`, `050/050`, the latter now including the allowed-actions
  policy).
- Hand-up open: atelier [PR #172](https://github.com/mike548141/atelier/pull/172) (`320/1220`).
