# Public-repo hardening (from the 2026-07-30 cold review)

The flip to PUBLIC created new surfaces. History and tree re-verified clean
cold (independent sweep on top of
[ADR 0009](../../../docs/decisions/0009-publish-safety-review.md)); these are
the residual hardening items, none blocking. Done already: private
vulnerability reporting enabled + [SECURITY.md](../../../SECURITY.md)
(2026-07-30);
`.claude/settings.json` untracked (session policy is not for publication). <!-- pathscan:allow:missing-path: gitignored local session policy, deliberately untracked -->
The review is recorded per REVIEW.md — cycle closed, 0 MAJOR — in
[docs/reviews/2026-07-29-1251-post-flip-cold-review.md](../../../docs/reviews/2026-07-29-1251-post-flip-cold-review.md);
this section's items are its [backlog] findings, and F5 (estate context in
public docs) is the one awaiting a ruling.
