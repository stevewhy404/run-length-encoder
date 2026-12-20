# Fastest Run-Length Encoder

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/stevewhy404/run-length-encoder/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/stevewhy404/run-length-encoder/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A Python 3.13 entry for the make.fun bounty
[Fastest Run-Length Encoder](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58):
encode one line of lowercase letters by run length, so `aaabbc`
becomes `a3b2c1`, as fast as possible.

The program reads the only file in `/input` (or `$MAKEFUN_INPUT_DIR`)
and writes the encoding to the matching `.out` file in `/output`
(or `$MAKEFUN_OUTPUT_DIR`). Run ends are found with one big-integer
XOR of the whole line against itself shifted by one byte, which
compares every byte with its neighbour in C; run letters and lengths
are then pulled out with `itertools.compress` and a split, and when
every count is a single digit the answer is assembled by interleaving
two byte strings in a `bytearray`.

## Run it

```sh
mkdir -p in out
printf 'aaabbc\n' > in/example.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/example.out
```

This prints `a3b2c1`. With no environment variables set, the program
reads from `/input` and writes to `/output`, as the grader mounts
them. No dependencies beyond the Python 3.13 standard library.
