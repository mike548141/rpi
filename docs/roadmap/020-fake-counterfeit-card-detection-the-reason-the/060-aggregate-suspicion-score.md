- [ ] **The aggregate suspicion score (its own ADR).** Cut out of `020/020`
      on 2026-12-20 (RB10 on `060/090`). The brand-set data model and its
      neutral `info` finding shipped. The score that would combine the soft
      signals is still to come, under the design constraints recorded on
      `020/020` from the
      [ADR 0007 addendum](../../../docs/decisions/0007-fingerprint-capacity-not-brand-reverse-index.md):
      hybrid (spec-impossible facts stay hard fails; soft signals aggregate
      into a separate, explained score), a suspicion index and never a
      probability, unknown ≠ suspicious early. **Waiting on data, not on a
      ruling:** it comes once the brand table is rich enough for weights to
      mean anything (`030/040`), and earns its own ADR then.
