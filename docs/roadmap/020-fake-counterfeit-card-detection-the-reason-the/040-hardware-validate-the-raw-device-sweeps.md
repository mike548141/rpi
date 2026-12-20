- [ ] 🛑 **Hardware-validate the raw-device sweeps on a real removable card.**
      Cut out of `020/010` on 2026-12-20 (RB10 on `060/090`). `rpi-sdverify
      --device …` (the corners sweep, with its power-of-two and decimal
      capacity probes) and `--device … --full` are shipped and file-tested,
      but neither has run against a real removable card. Both are
      destructive raw writes, gated behind `--yes` and a mounted-device
      refusal. **Done when** both have run on a genuine card and on a known
      fake (or a deliberately truncated test device), with the results
      recorded here. Needs hardware, so it joins the `010/010` watch.
