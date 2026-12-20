# sdbench pure-maths: the hand-rolled percentile helper (kept off statistics.quantiles for the 3.6
# floor) and the latency distribution built on top of it.
import errno
import io
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

import _loader  # noqa: F401 - puts src/ on sys.path so rpi_sdinfo imports
from rpi_sdinfo import bench as sdbench


class Percentile(unittest.TestCase):
  def test_extremes(self):
    vals = [1.0, 2.0, 3.0, 4.0, 5.0]
    self.assertEqual(sdbench._percentile(vals, 0), 1.0)
    self.assertEqual(sdbench._percentile(vals, 100), 5.0)

  def test_median_interpolation(self):
    self.assertEqual(sdbench._percentile([1.0, 2.0, 3.0, 4.0], 50), 2.5)

  def test_linear_interpolation_between_ranks(self):
    # 25th percentile of [0,10] -> rank 0.25 -> 2.5
    self.assertAlmostEqual(sdbench._percentile([0.0, 10.0], 25), 2.5)

  def test_single_and_empty(self):
    self.assertEqual(sdbench._percentile([7.0], 95), 7.0)
    self.assertEqual(sdbench._percentile([], 95), 0.0)

  def test_monotonic_ordering(self):
    vals = sorted(float(x) for x in range(1, 101))
    p50 = sdbench._percentile(vals, 50)
    p95 = sdbench._percentile(vals, 95)
    p99 = sdbench._percentile(vals, 99)
    self.assertLessEqual(p50, p95)
    self.assertLessEqual(p95, p99)


class LatencyStats(unittest.TestCase):
  def test_converts_seconds_to_ms(self):
    stats = sdbench._latency_stats([0.001, 0.002, 0.003])  # 1, 2, 3 ms
    self.assertAlmostEqual(stats['mean_ms'], 2.0)
    self.assertAlmostEqual(stats['min_ms'], 1.0)
    self.assertAlmostEqual(stats['max_ms'], 3.0)
    self.assertAlmostEqual(stats['p50_ms'], 2.0)

  def test_empty_is_all_zero(self):
    stats = sdbench._latency_stats([])
    self.assertEqual(set(stats.values()), {0.0})

  def test_keys_present(self):
    stats = sdbench._latency_stats([0.001])
    self.assertEqual(set(stats), {'mean_ms', 'p50_ms', 'p95_ms', 'p99_ms', 'min_ms', 'max_ms'})


class ResultPackaging(unittest.TestCase):
  def test_result_mbps_and_iops(self):
    # 10 MB in 1 s across 10 ops -> 10 MBps, 10 IOPS
    r = sdbench._result(10_000_000, 10, 1.0, [0.1] * 10)
    self.assertAlmostEqual(r['mbps'], 10.0)
    self.assertAlmostEqual(r['iops'], 10.0)
    self.assertAlmostEqual(r['lat_ms'], 100.0)
    self.assertIn('lat', r)

  def test_zero_elapsed_guarded(self):
    r = sdbench._result(1000, 5, 0.0, [])
    self.assertEqual(r['mbps'], 0.0)
    self.assertEqual(r['iops'], 0.0)

  def test_empty_results_shape(self):
    empty = sdbench.empty_results()
    self.assertIn('write', empty)
    self.assertIn('read', empty)


class SweepBlocks(unittest.TestCase):
  def test_full_range_survives_large_file(self):
    # A file bigger than the largest block keeps every requested block size
    blocks = sdbench._sweep_blocks(64 * 1024 * 1024)
    self.assertEqual(blocks, list(sdbench.SWEEP_BLOCKS))

  def test_clamps_and_dedups_small_file(self):
    # A 32 KiB file collapses 64 KiB/256 KiB/1 MiB into a single 32 KiB pass, keeping 4/16/32
    blocks = sdbench._sweep_blocks(32 * 1024)
    self.assertEqual(blocks, [4 * 1024, 16 * 1024, 32 * 1024])

  def test_tiny_file_is_single_pass(self):
    self.assertEqual(sdbench._sweep_blocks(1024), [1024])

  def test_sorted_ascending(self):
    blocks = sdbench._sweep_blocks(1024 * 1024, block_sizes=(1024 * 1024, 4 * 1024, 64 * 1024))
    self.assertEqual(blocks, sorted(blocks))


class FmtBlock(unittest.TestCase):
  def test_kib_and_mib(self):
    self.assertEqual(sdbench._fmt_block(4 * 1024), '4 KiB')
    self.assertEqual(sdbench._fmt_block(256 * 1024), '256 KiB')
    self.assertEqual(sdbench._fmt_block(1024 * 1024), '1 MiB')
    self.assertEqual(sdbench._fmt_block(2 * 1024 * 1024), '2 MiB')


class BlockSizeSweep(unittest.TestCase):
  def test_one_entry_per_block_over_real_file(self):
    # Small real IO: a 256 KiB file swept with three block sizes yields three well-formed entries
    fd, path = tempfile.mkstemp()
    os.close(fd)
    try:
      sizes = (4 * 1024, 64 * 1024, 256 * 1024)
      sweep = sdbench.block_size_sweep(path, 256 * 1024, block_sizes=sizes)
      self.assertEqual([e['block_bytes'] for e in sweep], list(sizes))
      for entry in sweep:
        self.assertIn('mbps', entry)
        self.assertIn('lat', entry)
        self.assertGreaterEqual(entry['mbps'], 0.0)
    finally:
      os.remove(path)

  def test_phase_callback_fires_per_block(self):
    fd, path = tempfile.mkstemp()
    os.close(fd)
    seen = []
    try:
      sdbench.block_size_sweep(path, 128 * 1024, block_sizes=(4 * 1024, 128 * 1024), on_phase=seen.append)
    finally:
      os.remove(path)
    self.assertEqual(seen, [4 * 1024, 128 * 1024])


def _tiny_main(tmp, *extra, seconds='0'):
  """Run the rpi-sdbench entry point in-process on a tiny job, returning (exit code, stdout, stderr). The random
  phases run for `seconds` (0 skips them, which keeps the suite fast; only the sequential write is exercised)"""
  out, err = io.StringIO(), io.StringIO()
  with mock.patch.object(sys, 'stdout', out), mock.patch.object(sys, 'stderr', err):
    code = sdbench.main(['--json', '--runs', '1', '--size-mb', '1', '--seconds', seconds, '--dir', tmp] + list(extra))
  return code, out.getvalue(), err.getvalue()


class DirectMode(unittest.TestCase):
  def setUp(self):
    self.tmp = tempfile.mkdtemp()

  def tearDown(self):
    for name in os.listdir(self.tmp):
      os.remove(os.path.join(self.tmp, name))
    os.rmdir(self.tmp)

  def test_default_reports_cache_hints(self):
    code, out, _ = _tiny_main(self.tmp)
    doc = json.loads(out)
    self.assertEqual(code, 0)
    self.assertEqual(doc['io_mode'], 'cache-hints')
    self.assertIsNone(doc['io_fallback_reason'])

  def test_no_o_direct_falls_back_with_reason(self):
    # Simulates macOS/Windows (and a Linux Python without the constant): numbers still come out
    with mock.patch.object(sdbench, 'O_DIRECT', 0), mock.patch.object(sys, 'platform', 'linux'):
      code, out, err = _tiny_main(self.tmp, '--direct')
    doc = json.loads(out)
    self.assertEqual(code, 0)
    self.assertEqual(doc['io_mode'], 'cache-hints')
    self.assertIn('os.O_DIRECT', doc['io_fallback_reason'])
    self.assertIn('os.O_DIRECT', err)
    self.assertGreater(doc['mean']['seq_write']['mbps'], 0.0)

  def test_not_linux_falls_back_with_reason(self):
    with mock.patch.object(sys, 'platform', 'darwin'):
      code, out, _ = _tiny_main(self.tmp, '--direct')
    doc = json.loads(out)
    self.assertEqual(code, 0)
    self.assertEqual(doc['io_mode'], 'cache-hints')
    self.assertIn('Linux-only', doc['io_fallback_reason'])

  def test_einval_on_open_falls_back(self):
    fake_flag = 0x40000000  # stands in for O_DIRECT so the real open still works where it is not defined
    real_open = os.open

    def open_refusing_direct(path, flags, *rest):
      if flags & fake_flag:
        raise OSError(errno.EINVAL, 'Invalid argument')
      return real_open(path, flags, *rest)

    with mock.patch.object(sdbench, 'O_DIRECT', fake_flag), \
         mock.patch.object(sdbench, '_direct_unavailable', return_value=None), \
         mock.patch.object(os, 'open', side_effect=open_refusing_direct):
      code, out, err = _tiny_main(self.tmp, '--direct')
    doc = json.loads(out)
    self.assertEqual(code, 0)
    self.assertEqual(doc['io_mode'], 'cache-hints')
    self.assertIn('EINVAL', doc['io_fallback_reason'])
    self.assertIn('EINVAL', err)
    self.assertGreater(doc['mean']['seq_write']['mbps'], 0.0)

  def test_einval_on_first_io_falls_back(self):
    # Some filesystems accept the open and only refuse the first IO
    real_write = os.write
    calls = []

    def write_refusing_first(file_descriptor, data):
      calls.append(1)
      if len(calls) == 1:
        raise OSError(errno.EINVAL, 'Invalid argument')
      return real_write(file_descriptor, data)

    with mock.patch.object(sdbench, 'O_DIRECT', 0), \
         mock.patch.object(sdbench, '_direct_unavailable', return_value=None), \
         mock.patch.object(os, 'write', side_effect=write_refusing_first):
      code, out, _ = _tiny_main(self.tmp, '--direct')
    doc = json.loads(out)
    self.assertEqual(code, 0)
    self.assertEqual(doc['io_mode'], 'cache-hints')
    self.assertIn('EINVAL', doc['io_fallback_reason'])

  def test_direct_code_path_runs_without_the_flag(self):
    # With the O_DIRECT bit patched to 0 the aligned-buffer path (mmap, lseek, readv) runs on any POSIX host, so
    # its own logic is covered even where the kernel flag is not; what the flag does is covered by the Linux test
    if not hasattr(os, 'readv'):
      self.skipTest('os.readv is POSIX-only')
    with mock.patch.object(sdbench, 'O_DIRECT', 0), mock.patch.object(sdbench, '_direct_unavailable', return_value=None):
      mode = sdbench.IoMode(True)
      metrics = sdbench.benchmark_once(os.path.join(self.tmp, 'f'), 64 * 1024, duration_s=0.05, io_mode=mode)
    self.assertEqual(mode.name, 'O_DIRECT')
    self.assertEqual(os.path.getsize(os.path.join(self.tmp, 'f')), 64 * 1024)
    self.assertGreater(metrics['rand_read']['iops'], 0.0)
    self.assertGreater(metrics['rand_write']['iops'], 0.0)

  def test_other_errors_are_not_swallowed(self):
    # Only EINVAL means "filesystem lacks O_DIRECT"; a full disk must still surface
    with mock.patch.object(sdbench, 'O_DIRECT', 0), \
         mock.patch.object(sdbench, '_direct_unavailable', return_value=None), \
         mock.patch.object(os, 'write', side_effect=OSError(errno.ENOSPC, 'No space left on device')):
      with self.assertRaises(OSError):
        sdbench.sequential_write(os.path.join(self.tmp, 'f'), 64 * 1024, io_mode=sdbench.IoMode(True))

  def test_block_size_rounds_down_to_alignment(self):
    self.assertEqual(sdbench._direct_block(512 * 1024), 512 * 1024)
    self.assertEqual(sdbench._direct_block(6000), 4096)
    self.assertEqual(sdbench._direct_block(100), 4096)

  def test_aligned_buffer_is_page_sized_and_filled(self):
    buffer = sdbench._aligned_buffer(8192, True)
    try:
      self.assertEqual(len(buffer), 8192)
      self.assertNotEqual(buffer[:64], b'\0' * 64)
    finally:
      buffer.close()

  @unittest.skipUnless(sys.platform.startswith('linux') and sdbench.O_DIRECT, 'O_DIRECT is Linux-only')
  def test_real_o_direct_run(self):
    # Only the filesystem can say yes: tmpfs and some FUSE mounts refuse, which the tool handles by falling back
    code, out, _ = _tiny_main(self.tmp, '--direct', seconds='1')
    doc = json.loads(out)
    self.assertEqual(code, 0)
    if doc['io_mode'] != 'O_DIRECT':
      self.skipTest('filesystem under the temp dir refuses O_DIRECT: ' + str(doc['io_fallback_reason']))
    self.assertIsNone(doc['io_fallback_reason'])
    for phase in ('seq_write', 'rand_write', 'rand_read'):
      self.assertGreater(doc['mean'][phase]['iops'], 0.0)


if __name__ == '__main__':
  unittest.main()
