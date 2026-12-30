"""Check coherent rejection and internal clean bits on small spin blocks."""
from itertools import product
from math import comb, fsum, sqrt


def pack(x):
    """Map vacuum and all three singletons to the high-bit-zero sector."""
    return {0b011: 0b100, 0b100: 0b011}.get(x, x)


def triple_basis():
    # Rows 0..3 read the Dicke amplitudes. Complete the weight-one
    # and weight-two sectors with two orthogonal differences each.
    rows = [[float(x.bit_count() == j) for x in range(8)] for j in range(4)]
    for i, j, k in [(1, 2, 4), (3, 5, 6)]:
        for a, b, c in [(1, -1, 0), (1, 1, -2)]:
            rows.append([{i: a, j: b, k: c}.get(x, 0) for x in range(8)])
    return [[v / sqrt(sum(u*u for u in row)) for v in row] for row in rows]


def dot(a, b):
    return fsum(x*y for x, y in zip(a, b))


def transform(state, rows, shift):
    out = [0.0] * 512
    for base in range(512):
        if base & (7 << shift):
            continue
        block = [state[base | (i << shift)] for i in range(8)]
        for j, row in enumerate(rows):
            out[base | (j << shift)] = dot(row, block)
    return out


def check_spans():
    rows = triple_basis()
    for i, j in product(range(8), repeat=2):
        assert abs(dot(rows[i], rows[j]) - (i == j)) < 1e-14
    tested, worst = 0, 0.0
    for cut in range(10):
        # Number sites from the low bit. Only a strict interior cut
        # can break symmetry on a three-site leaf.
        intact = [s for s in (0, 3, 6) if not s < cut < s+3]
        for a, b in product(range(cut+1), range(10-cut)):
            size = comb(cut, a) * comb(9-cut, b)
            state = [float((x >> cut).bit_count() == b and x.bit_count() == a+b)
                     / sqrt(size) for x in range(512)]
            dicke = [float(x.bit_count() == a+b) / sqrt(comb(9, a+b))
                     for x in range(512)]
            overlap = dot(dicke, state)
            rejected = [v - overlap*w for v, w in zip(state, dicke)]
            assert abs(dot(rejected, dicke)) < 1e-13
            raw = state
            for s in (0, 3, 6):
                raw = transform(raw, rows, s)
                rejected = transform(rejected, rows, s)
            assert abs(dot(rejected, rejected) + overlap**2 - 1) < 1e-13
            # The three high bits after raw compression feed the header.
            assert fsum(v*v for x, v in enumerate(raw)
                        if (x & 0b100100100).bit_count() > 1) < 1e-12
            leakage = fsum(v*v for x, v in enumerate(rejected)
                           if any(x & (4 << s) for s in intact))
            worst = max(worst, leakage)
            tested += 1
    assert worst < 1e-12
    print(f"{tested} two-Dicke inputs, maximum squared leakage {worst:.3g}")


def check_workspace():
    assert all(pack(pack(x)) == x for x in range(8))
    assert pack(0) == 0
    assert all(pack(x) < 4 for x in range(8) if x.bit_count() <= 1)
    tested = 0
    for triples in product(range(8), repeat=3):
        # Three triples come from distinct leaves after compression.
        if sum(x.bit_count() > 1 for x in triples) > 1:
            continue
        candidates = sum((pack(x) >> 2) << i for i, x in enumerate(triples))
        assert pack(candidates) < 4
        tested += 1
    for q in range(1, 9):
        side = 9*q
        groups = [[(leaf+j)*side + offset+k for j, k in product(range(3), repeat=2)]
                  for leaf in range(0, side, 3) for offset in range(0, side, 3)]
        assert sorted(i for group in groups for i in group) == list(range(side**2))
        assert len(groups) == side**2 // 9
    print(f"{tested} admissible nine-bit words, disjoint workspace groups for q=1..8")


if __name__ == "__main__":
    check_spans()
    check_workspace()
