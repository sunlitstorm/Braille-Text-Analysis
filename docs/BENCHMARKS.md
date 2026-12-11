
# Translation Benchmarks

This document records performance measurements for the Python Braille translation engine.

## Methodology

The benchmark uses `time.perf_counter()` to measure translation time.

- 20 warm-up iterations per input
- 7 measured batches per input
- Approximately 100,000 input characters processed per batch
- Iterations per batch are scaled according to input length
- Median time per translation is reported to reduce the effect of timing fluctuations
- Word-boundary markers (`None`) are excluded from Braille cell counts

## Results

Environment: Python 3.14.0

| Input | Characters | Iterations per batch | Braille cells | Median time per translation |
|---|---:|---:|---:|---:|
| Short text | 12 | 8,333 | 11 | 0.0060 ms |
| Long text | 11,200 | 8 | 8,900 | 2.2404 ms |
| Numbers and punctuation | 39 | 2,564 | 34 | 0.0097 ms |
| Contractions | 2,180 | 45 | 555 | 0.3439 ms |

These measurements are illustrative, not performance guarantees. Results vary with hardware and system load.

## Reproducing the benchmark

From the repository root, run:

```bash
python3 -m benchmarks.benchmark_translation
```
