# Fastest Run-Length Encoder

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/vivcupu21/rle-fastest-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/vivcupu21/rle-fastest-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme)

Entry for the make.fun bounty "Fastest Run-Length Encoder": `main.py`
(Python 3.13, standard library only) reads the single input file in
`/input` — one line of lowercase letters — and writes its run-length
encoding (for example `aaabbc` becomes `a3b2c1`) to the matching file
in `/output`.

The encoder adapts to the input shape, estimated from a small sample:

- Mostly single letters: the all-ones encoding is built with two
  C-level strided bytearray copies, then the few longer runs (located
  with C-level searches for doubled letters) are spliced in.
- Very long runs: `itertools.groupby` skips over them in C.
- Everything else: a tight byte loop with a cached count table.

## License

MIT — see [LICENSE](LICENSE).
