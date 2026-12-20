- [ ] **Wire the corners sweep into `rpi-sdinfo`.** Cut out of `020/010` on
      2026-12-20 (RB10 on `060/090`), e.g. as `--capacity-check --raw
      --device …`. Deliberately not wired yet: a destructive raw write to
      the wrong device must not ship untested on hardware. **Blocked on**
      `020/040`.
