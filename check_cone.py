"""Finite exact checks for the two-dimensional light-cone reduction.

Python 3 standard library only. Integer weights have a common denominator
at each stage. The direct computation and the reduced computation use
different initializations and different update loops. No random sampling.
"""
from collections import defaultdict
from fractions import Fraction


def rounds(h, w, t):
    """Even matching, odd matching along each axis of a periodic grid."""
    assert min(h, w, t) > 0 and h % 2 == w % 2 == 0
    layers = []
    for dy, dx in ((0, 1), (1, 0)):
        for phase in (0, 1):
            pairs = []
            for y in range(h):
                for x in range(w):
                    if (y * dy + x * dx) % 2 == phase:
                        i = w * y + x
                        j = w * ((y + dy) % h) + (x + dx) % w
                        pairs.append((i, j))
            assert sorted(i for edge in pairs for i in edge) == list(range(h*w))
            layers.append(pairs)
    return layers * t


def direct(n, q, layers):
    """Full sweep. Sum the first perfect matching with W inputs analytically."""
    first = layers[0]
    # (q/(q+1))^2 (1+2q/(q^2+1)) = q^2/(q^2+1) per equal pair.
    states = {0: q**n}
    denom = (q*q+1)**len(first)
    for i, j in first:
        pair = (1 << i) | (1 << j)
        states.update({bits | pair: weight for bits, weight in states.items()})
    for layer in layers[1:]:
        for i, j in layer:
            updated = defaultdict(int)
            pair = (1 << i) | (1 << j)
            for bits, weight in states.items():
                if bits & pair in (0, pair):
                    updated[bits] += weight * (q*q+1)
                else:
                    updated[bits | pair] += weight*q
                    updated[bits & ~pair] += weight*q
            states = updated
            denom *= q*q+1
    # Invariant overlaps with each uniform spin and the excess over Haar.
    counts = [0]*(n+1)
    for bits, weight in states.items():
        counts[bin(bits).count('1')] += weight
    assert sum(c*q**a for a, c in enumerate(counts)) == denom*q**n
    assert sum(c*q**(n-a) for a, c in enumerate(counts)) == denom*q**n
    excess = sum(c*(q**a-1)*(q**(n-a)-1) for a, c in enumerate(counts))
    assert excess == (q**n+1)*sum(counts) - 2*denom*q**n
    return states, denom


def submasks(full):
    mask = full
    while True:
        yield mask
        if not mask:
            break
        mask = (mask-1) & full


def reduced(n, q, layers, core, beta):
    """Cone only. Keep exact core coordinates, test other outputs by beta."""
    assert not core & beta
    for layer in layers[:4]:
        for i, j in layer:
            if not (core & ((1 << i) | (1 << j))):
                assert ((beta >> i) & 1) == ((beta >> j) & 1)
    active = core
    program = []
    for layer in reversed(layers):
        kept = []
        for i, j in layer:
            a, b = 1 << i, 1 << j
            if active & (a | b):
                dropped = (a | b) & ~active
                kept.append((a, b, dropped))
                active |= a | b
            else:
                assert bool(beta & a) == bool(beta & b)
        program.append(kept)
    width = bin(active).count('1')
    assert width <= 16  # keep the example memory use bounded
    # Directly enumerate all W configurations in the cone.
    # The inactive bits remain set to their prescribed exterior values.
    states = {x | (beta & ~active): (q**width, 0) for x in submasks(active)}
    denom = (q+1)**width
    for kept in reversed(program):
        for a, b, dropped in kept:
            assert active & a and active & b
            nxt = {}
            for x, (weight, cost) in states.items():
                mismatch = bool(x & a) != bool(x & b)
                for flip in ((a, b) if mismatch else (0,)):
                    y = x ^ flip
                    assert bool(y & a) == bool(y & b)
                    wrong = (y ^ beta) & dropped
                    y ^= wrong
                    # A mismatch flips one site. Resetting a removed spin to
                    # beta accounts for the second possible charged event.
                    assert bin(x ^ y).count('1') <= int(mismatch)+int(bool(wrong))
                    factor = q if mismatch else q*q+1
                    if dropped and not wrong:
                        factor *= q
                    old, least = nxt.get(y, (0, cost+int(mismatch)))
                    nxt[y] = old+weight*factor, min(least, cost+int(mismatch))
            states = nxt
            denom *= q*q+1
            if dropped:
                denom *= q
            active &= ~dropped
        assert all(mass <= denom for mass, _ in states.values())
    assert active == core
    result = {}
    for y, (weight, cost) in states.items():
        assert y & ~active == beta
        # A surviving discrepancy with both endpoints in the core requires
        # at least one true mismatch per round, excluding boundary penalties.
        if any((core >> i) & (core >> j) & ((y >> i) ^ (y >> j)) & 1
               for layer in layers[:4] for i, j in layer):
            assert cost >= len(layers)//4
        result[y & active] = Fraction(weight, denom)
    saved = n*len(layers)//2 - sum(map(len, program))
    return result, width, saved


def check(h, w, t, q, cases):
    n = h*w
    schedule = rounds(h, w, t)
    full, denom = direct(n, q, schedule)
    tested = saved = 0
    widths = []
    for core, beta in cases:
        cone, width, omitted = reduced(n, q, schedule, core, beta)
        widths.append(width)
        saved += omitted
        # Directly test the full coefficients, multiplying by q^(-distance)
        # on exterior sites only. Include core patterns with zero weight.
        reference = defaultdict(int)
        exact = defaultdict(int)
        for bits, weight in full.items():
            distance = bin((bits ^ beta) & ~core).count('1')
            reference[bits & core] += weight*q**(n-distance)
            if distance == 0:
                exact[bits & core] += weight
        for pattern in submasks(core):
            value = cone.get(pattern, Fraction(0))
            assert Fraction(exact[pattern], denom) <= value
            assert value == Fraction(reference[pattern], denom*q**n)
            tested += 1
    print(f"{h}x{w}  T={t}  q={q}: {tested} coefficients, "
          f"max input sites saved {n-min(widths)}, omitted gates summed {saved}")


def columns(h, w, cols):
    return sum(1 << (y*w+x) for y in range(h) for x in cols)


def tests():
    # Exhaust all 2x2 cores and admissible exterior tests.
    schedule = rounds(2, 2, 1)
    cases = []
    for core in range(1, 16):
        for beta in submasks(15 ^ core):
            if all((core & ((1 << i) | (1 << j))) or
                   ((beta >> i) & 1) == ((beta >> j) & 1)
                   for layer in schedule for i, j in layer):
                cases.append((core, beta))
    check(2, 2, 2, 3, cases)
    # Both constant and nonconstant exterior tests on larger tori.
    check(4, 4, 1, 2, [
        (1, 0), (3, 0), (0x0033, 0xffcc), (0x5555, 0x2222),
        (0x0f0f, 0xf000), (0x9999, 0x6666), (0x3333, 0)])
    check(4, 4, 2, 2, [(0x0033, 0), (0x5555, 0x8888)])
    check(2, 8, 2, 2, [
        (columns(2, 8, [0, 1]), 0),
        (columns(2, 8, [1, 2, 5, 6]), columns(2, 8, [3, 4]))])
    check(2, 10, 1, 3, [
        (columns(2, 10, [2, 3]), 0),
        (columns(2, 10, [2, 7]), columns(2, 10, [3, 4, 5, 6])),
        (columns(2, 10, [1, 2, 7, 8]), columns(2, 10, [3, 4, 5, 6]))])
    print("All exact cone, overlap, prefix and discrepancy tests passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active.")
    tests()
