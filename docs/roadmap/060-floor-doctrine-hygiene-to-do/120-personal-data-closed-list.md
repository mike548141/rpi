- [ ] 🎯 **Personal-data closed list: `docs/PERSONAL-DATA.md` is owed, and
    only Mike can grant its entries.** Queued 2026-12-06 by a fleet health
    sweep. That sweep declared `"visibility": "public"` in
    `.atelier-floor.json`, so the floor now compares the declaration with
    GitHub, and atelier's `pdlistscan` covers this repo. Its one finding is
    `no-list`: a public repo keeps a closed list of the personal data it
    holds on purpose, each entry granted by the principal. It warns today
    and **blocks every commit and CI run from 2027-03-08**.
    - **What the list would hold** (counted 2026-12-06 with `git grep -l`):
      the hosting account name, in 24 tracked files (workflows, README,
      CONTRIBUTING, SECURITY, CHANGELOG, `pyproject.toml`, the man page, the
      `src/` headers, one test and the record stores); and the author's full
      name, in 10 (the `src/` headers, `pyproject.toml`, the man page,
      `archive/`, plus records). The `src/` and man-page lines carry
      personal-data `leakscan:allow` markers. Once the list exists, each such
      marker must sit in a file an entry names, or it is an `unlisted-marker`.
    - **Grounds already on record:** [ADR 0009](../../decisions/0009-publish-safety-review.md)
      keeps the byline as deliberate attribution and lists "real name and
      company become public" as a residual risk the owner accepts on the flip.
      Whether that counts as the grant, or the grant needs his own words, is
      his call. A session never writes an entry on its own judgement.
    - **Shape:** atelier's own `docs/PERSONAL-DATA.md` (`## PDn — title`, then <!-- pathscan:allow:missing-path: atelier's own file of that name, a sibling repo -->
      `Data`, `Why held`, `Granted by`, `May stand in`).
    - **Done when** the list exists with Mike's grants and `pdlistscan`
      reports 0 findings on the CI plane.
