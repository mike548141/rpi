- [x] 🚩 **`docs/MODEL-ECONOMICS.md` repeats and CONTRADICTS house doctrine.**
      Queued 2026-08-09 from atelier's estate-wide duplication audit. This item previously read *"this repo's file is its own document, not a
      doctrine pointer, so nothing is stale"*, and treated the question as a cosmetic rename. **That claim was
      false**, and is corrected here rather than quietly replaced, because it is precisely what kept the file
      unexamined: 69 lines, **zero references pointing up**, self-described as *"Adapted from the sibling
      `ros`/`tiki` policy"* — a copy of a copy, and the sibling it came from carries the same defects.
      Mike ruled the governing rule 2026-08-09 (atelier `docs/method/PROPAGATION.md` § *Who is a child, and what a <!-- pathscan:allow:missing-path: atelier-relative path, a sibling repo -->
      child may hold*): a child may **add** freely, may **never repeat** doctrine the parent owns, and may **never
      conflict** with it absent a specific principal ruling recorded here. Two of these are conflicts, not repeats:
      - **The two-pool billing table** (`Plan-included` vs `Usage-billed`, Fable 5 pinned to usage-billed "real
        money") was superseded by billing-state-of-the-marginal-token — billing state belongs to the *token*, not
        the model, and a plan can move the same model between plan-included, capped and usage-billed over time.
        It has. This file states as standing fact something that must be read off the current plan at session open.
      - **The fixed model-to-role mapping** ("Opus the workhorse, Fable the reviewer") was replaced by
        tier-by-risk: the seat is assigned by the work's capability needs and risk, never by which pool is cheaper.
      Also stale: the price table, the model names (Opus 4.8), and "cache TTL is 5 minutes" as the only TTL.
      **This repo is PUBLIC**, which raises the cost of leaving it — the stale prices and superseded model are
      published claims, and a reader has no way to tell a drifted copy from current guidance.
      Not theoretical: a sibling's copy of this same document *"drifted 17 days behind a provider change, and
      misled a session into arguing from a falsified fact"*. That sibling has since been trimmed to repo-local
      facts and is the worked recipe. **Fix:** keep only what atelier cannot hold — this repo's own measured read
      path, its own applications, and the no-live-hardware review caveat, which is genuinely repo-local and worth
      keeping — and replace every restated rule with a pointer to atelier `docs/method/ECONOMICS.md` read at the <!-- pathscan:allow:missing-path: atelier-relative path, a sibling repo -->
      pin. Delete the billing table and the role mapping outright rather than correcting them: a corrected copy is
      still a copy, and drifts again at the next provider move. Do the `→ docs/ECONOMICS.md` rename in the same <!-- pathscan:allow:missing-path: the rename target this item proposes, not yet made -->
      pass (atelier renamed its own in `b639513`), so the link churn is paid once.
    - **2026-10-26 (pin bump to `0a2b7a7`)**: the parent moved again and widened the conflict. `ECONOMICS.md` now
      carries the principal's 2026-09-19 rule, *"the cheapest model that can do a good job is the one that should be
      used for every job including orchestration"*. A session states its tier and does not ask. Review stays on
      the tier the principal names. So this file's fixed role mapping now contradicts two parent rulings, not
      one. The fix above is unchanged: delete it, and point up.
    - **Claimed 2026-12-20-1506 UTC** (claimed 2026-12-20-1506, wt: detached worktree `work-rpi-1-1502`), headless
      work run, session `e57c639e-2c45-419d-865e-6cdc06f7cff6`.
    - **2026-12-20, done** (same session as the claim). The file is now
      [`docs/ECONOMICS.md`](../../ECONOMICS.md), renamed and rewritten as the
      item's fix asked. **Deleted outright:** the two-pool billing table, the
      price table, the model names, the fixed build/review role mapping, the
      restated session-hygiene list, the 5-minute cache TTL and the
      rules-of-thumb section. Every one is a plan fact or a house rule, now
      reached by a pointer to atelier `docs/method/ECONOMICS.md` (read at
      `c8ad7c62`, in the sections the old file restated: *Match the model to
      the job*, *Session hygiene*, the person-local foot). **Kept, as
      repo-local:** where review pays most here (the Linux path no dev box or
      CI runner can execute), now deferring to `REVIEW.md` on when a review is
      owed rather than saying review is "available, not mandated"; and the
      every-session read path, re-measured 2026-12-20 (~8k tokens of repo
      docs), with its history. Links updated in `CLAUDE.md` and
      `docs/roadmap/README.md`; records and reviews that cite the old name
      keep it, as history. The new file is wrapped to 85 columns, so
      `wrapscan` drops from 98 lines to 79 (`060/110`).
      review: not warranted — the change deletes restated doctrine and points
      up; the one claim it keeps was already on the board as repo-local.
