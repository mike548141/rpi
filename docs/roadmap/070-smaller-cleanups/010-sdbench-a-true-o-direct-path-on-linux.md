- [ ] ⏳ **`sdbench`: a true O_DIRECT path on Linux.**
      Optional, with aligned buffers, for the most accurate device-level numbers.
      ✅ Latency percentiles (not just the mean) shipped in 0.8. ✅ **Progressively-larger block sizes** shipped as
      `rpi-sdbench --block-sweep` (post-0.9.1): an opt-in sequential-write throughput-vs-block-size curve (4 KiB →
      1 MiB), diagnostic of a controller whose small-block writes collapse or never scale. The O_DIRECT path still
      needs a real Pi to validate.
    - **2026-12-20: ✅ built and CI-verified; only the Pi run is owed.**
      `rpi-sdbench --direct` (work run, session
      `e57c639e-2c45-419d-865e-6cdc06f7cff6`; built by a Sonnet subagent and
      read line by line before landing, in the commit "sdbench: opt-in
      --direct"). Opens the test file with `O_DIRECT` and does all IO
      through an anonymous `mmap` (page-aligned) buffer, with reads filled in
      place by `os.readv`. Blocks round down to 4 KiB multiples. It falls
      back to the cache-bypass hints, saying why, where the platform lacks
      `O_DIRECT` or the open or first IO fails with `EINVAL`; any other error
      still surfaces. The text output and `--json` (`io_mode`,
      `io_fallback_reason`) name the mode used. Without `--direct` the IO path
      is unchanged; the text output gains one "IO mode" note on its summary
      heading. **Verified:** 10 new tests. CI at that commit is green on all
      13 jobs, ruff included. The four Ubuntu jobs report 0 skips, and the
      real-O_DIRECT test skips itself whenever the mode it gets back is not
      `O_DIRECT`, so it ran true `O_DIRECT` IO on the runners' filesystems.
      **Still owed:** a run against an SD card on a Pi, the `010/010` watch.
      Until then the numbers are proven to come from the `O_DIRECT` path, not
      proven right for an SD card. `rpi-sdinfo --direct` passes it through to
      the combined tool's benchmark (a follow-up commit the same session, with
      a smoke test; the JSON carries `benchmark.io_mode`).
      review: owed before the Pi run trusts it — a new IO path in shipped
      code that no hardware has run. Not briefed by this run, because this
      run built it; the next brief-writer can take it.
