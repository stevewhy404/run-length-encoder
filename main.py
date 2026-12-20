import os
from itertools import compress

# Marker table: a zero byte (inside a run) becomes a filler letter,
# any nonzero byte (the last letter of a run) becomes a newline.
MARKER = bytes(10 if i else 97 for i in range(256))
# Digit table: a chunk length of 0..8 (a run of 1..9) becomes its digit.
DIGIT = bytes(49 + i if i < 9 else 63 for i in range(256))
# Count strings for chunk lengths 0..1000 (runs of 1..1001).
COUNTS = tuple(map(str, range(1, 1002)))


def encode(data):
    n = len(data)
    x = int.from_bytes(data)
    # Byte i of d is data[i] XOR data[i+1] (the last byte XOR 0), so it
    # is nonzero exactly at the last letter of each run.  The big-int
    # shift and XOR do that comparison for every byte in C.
    d = (x ^ (x << 8)).to_bytes(n + 1, "big")[1:]
    # Splitting the marked bytes on the run ends leaves one chunk per
    # run, each one byte shorter than the run itself.
    chunks = d.translate(MARKER).split(b"\n")
    del chunks[-1]
    if b"\x00" * 9 not in d:
        # Every run has at most 9 letters, so every count is one
        # digit and the answer is letters and digits interleaved.
        digits = bytes(map(len, chunks)).translate(DIGIT)
        letters = bytes(compress(data, d))
        out = bytearray(2 * len(letters) + 1)
        out[0:-1:2] = letters
        out[1:-1:2] = digits
        out[-1] = 10
        return bytes(out)
    letters = list(map(chr, compress(data, d)))
    counts = [COUNTS[l] if l < 1001 else str(l + 1) for l in map(len, chunks)]
    out = [None] * (2 * len(letters))
    out[::2] = letters
    out[1::2] = counts
    return ("".join(out) + "\n").encode()


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read().rstrip(b"\r\n")
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        handle.write(encode(data))


if __name__ == "__main__":
    main()
