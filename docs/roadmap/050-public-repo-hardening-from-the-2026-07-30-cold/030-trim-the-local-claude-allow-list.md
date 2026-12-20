- [ ] 🎯 **Trim the local Claude allow-list.** Public issues/PRs are untrusted input
      to AI sessions, and the auto-allow
      list includes destructive verbs (`rm`, `chmod`, …). The list is no longer published (untracked 2026-07-30) but
      the risk is what runs unprompted, not who can read the list.
    - **Claimed 2026-12-20-1506 UTC** (claimed 2026-12-20-1506, wt: detached worktree `work-rpi-1-1502`), headless
      work run, session `e57c639e-2c45-419d-865e-6cdc06f7cff6`.
    - **2026-12-20: released unbuilt; a ruling is owed first.** The claim
      above was dropped the same hour, for two reasons. (1) The file,
      `.claude/settings.json`, is gitignored, so it exists only in the primary <!-- pathscan:allow:missing-path: gitignored local session policy, deliberately untracked -->
      checkout, which a worktree run may not edit. (2) The item pulls against
      a standing instruction in this repo's `CLAUDE.md`: *"keep
      `.claude/settings.json`'s Bash allow-list broad … the user is strongly <!-- pathscan:allow:missing-path: quotes CLAUDE.md on the gitignored local session policy -->
      averse to permission prompts"*. Choosing between the two is the
      principal's call, not a session's.
    - **What the list holds** (read, not changed, 2026-12-20): 56 entries,
      among them `Bash(git:*)`, `Bash(python3:*)`, `Bash(python:*)`,
      `Bash(pip:*)`, `Bash(env:*)`, `Bash(source:*)`, `Bash(rm:*)`,
      `Bash(chmod:*)`, `Bash(mv:*)`, `Bash(ln:*)` and `Bash(rpi-sdverify:*)`.
    - 🔎 **The finding that shapes the choice:** `python3:*`, `python:*`,
      `env:*` and `source:*` each run arbitrary code. So taking out `rm` and
      `chmod` alone changes almost nothing: the same act is one
      `python3 -c` away. Trimming only means something if those go too,
      and then nearly every working command prompts. The one entry with a
      concrete, repo-specific risk is `Bash(rpi-sdverify:*)`: it auto-allows
      `rpi-sdverify --device <dev> --yes`, a raw destructive write to a
      block device, with the `--yes` gate passed by the same session.
    - 🎯 **The ask, with options:**
      - **A. Keep the list broad and close this item as declined**, on the
        reason above. Costs nothing and keeps the no-prompts preference. The
        risk stays, and is real only when a session reads untrusted public
        text (an issue or PR body) and acts on it.
      - **B. Remove only `Bash(rpi-sdverify:*)`** (or narrow it to
        `Bash(rpi-sdverify --dir:*)`, the mode that fills free space on a
        mounted filesystem and leaves existing data alone). One
        prompt, only before a real raw-device write, which is the act the
        `--yes` gate exists for. Leaves the generic code-execution entries
        as they are.
      - **C. Full trim:** drop the destructive verbs and the
        code-execution entries. The only option that closes the item's
        stated risk; it also brings back the prompts this repo's `CLAUDE.md`
        says to avoid, on nearly every session.
      - **Recommendation: B**, then close the item. It removes the one
        auto-allowed act that can destroy data on hardware, at the cost of
        one prompt that fires only before that act. It does not pretend that
        trimming `rm` makes a session safe while `python3:*` stays. (Assumed,
        not checked: the exact pattern syntax Claude Code needs to allow
        `--dir` but not `--device`. Verify it before relying on B's
        narrower form.)
