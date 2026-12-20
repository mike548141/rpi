# Economics: what is local to this repo

How to pick a model, keep a session token-efficient, and spend review is house
doctrine. It lives in atelier's method doc [`ECONOMICS.md`][econ], read at the
pin in [`CLAUDE.md`](../CLAUDE.md). This file does not restate it. In
particular it holds no price table, no model roster and no fixed "this model
builds, that one reviews" mapping. Each of those is a plan fact or a house rule
that changes, and a copy here would drift (board `060/050`). Read the current
plan and the house rule at session open instead.

What follows is only what atelier cannot know about this repo.

## Where a review earns its cost here

atelier's `REVIEW.md` decides when a review is owed and on which tier. This
repo adds one fact for weighing one: **there is no Pi in the dev environment**
(board `010/010`). So `gather_linux()` and `sdbench`'s Linux IO path cannot be
executed here, and the CI runners have no SD card either. Careful review of
logic that cannot be run is worth more than review of code the test suite
already exercises. When review is being spent on this repo, that path is where
it pays most.

Nothing here touches live infrastructure: a wrong change costs a bad release,
not a broken host. That is a reason to size a review's ceremony to the risk
(atelier `ECONOMICS.md` § *Match the ceremony to the risk*), not a rule of its
own.

## The every-session read path

Measured 2026-12-20, at 4 characters ≈ 1 token:

| Read at session start | Size |
| :-- | --: |
| `CLAUDE.md` (the inlined floor plus this repo's map) | ~4.2k tokens |
| `docs/ROADMAP.md`, the generated board index | ~1.3k tokens |
| The newest three files in `docs/sessions/` | ~1.3k tokens |
| `docs/ARCHITECTURE.md`, on demand | ~1.5k tokens |

That is roughly 8k tokens of repo docs, on top of the harness's own fixed
load. The floor copy is most of `CLAUDE.md` and is verbatim by rule, so it is
not a trimming target.

How it got lean, so the next change keeps it that way: on 2026-07-08 the
monolithic roadmap (the whole 0.3 → 0.9 history, 5k+ tokens) was split into a
lean roadmap, a completed-detail archive and an append-only session log. On
2026-08-17 the board became one file per item under `docs/roadmap/`, with
`docs/ROADMAP.md` generated as the index, so item detail loads only when
opened. On 2026-11-20 the session log became one file per session in
`docs/sessions/`, and the pre-split archive froze at
`docs/roadmap/990-done-before-the-split/`. The house rule behind all three is
atelier `ECONOMICS.md` § *Session hygiene*: bulk stays off the hot path.

[econ]: https://github.com/mike548141/atelier/blob/main/docs/method/ECONOMICS.md
