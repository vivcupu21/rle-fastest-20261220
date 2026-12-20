import os

CB = [str(i).encode() for i in range(1000)]


def encode_sparse(d):
    # Most runs are single letters: build the all-ones encoding with two
    # C-level strided copies, then splice in the few longer runs, which
    # are located with C-level searches for doubled letters.
    base = bytearray(2 * len(d))
    base[0::2] = d
    base[1::2] = b"1" * len(d)
    runs = []
    for c in range(97, 123):
        needle = bytes((c, c))
        i = d.find(needle)
        while i >= 0:
            j = i + 2
            while j < len(d) and d[j] == c:
                j += 1
            runs.append((i, j, c))
            i = d.find(needle, j)
    if not runs:
        return base
    runs.sort()
    out = bytearray()
    last = 0
    for s, e, c in runs:
        out += base[last * 2:s * 2]
        out.append(c)
        out += CB[e - s] if e - s < 1000 else str(e - s).encode()
        last = e
    out += base[last * 2:]
    return out


def encode_long(d):
    # Very long runs: let itertools.groupby skip over them in C.
    from itertools import groupby

    parts = []
    for k, g in groupby(d):
        n = len(list(g))
        parts.append(bytes((k,)) + (CB[n] if n < 1000 else str(n).encode()))
    return b"".join(parts)


def encode(d):
    if len(d) >= 20000:
        sample = d[:4096]
        runs = 1
        prev = sample[0]
        for ch in sample[1:]:
            if ch != prev:
                runs += 1
                prev = ch
        avg = len(sample) / runs
        if avg < 1.25:
            return encode_sparse(d)
        if avg > 30:
            return encode_long(d)
    out = bytearray()
    prev = d[0]
    cnt = 1
    for ch in d[1:]:
        if ch == prev:
            cnt += 1
        else:
            out.append(prev)
            out += CB[cnt] if cnt < 1000 else str(cnt).encode()
            prev = ch
            cnt = 1
    out.append(prev)
    out += CB[cnt] if cnt < 1000 else str(cnt).encode()
    return out


name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read().rstrip(b"\r\n")
stem = name[:-3] if name.endswith(".in") else name
with open("/output/" + stem + ".out", "wb") as f:
    if data:
        f.write(encode(data))
