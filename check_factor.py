"""Finite exact checks for the parity heat-bath factorization.

K is one physical sweep. With H the sum of virtual pair heat baths,
exp(-t L_path) K is exp(-t H) K times a positive scalar. Check H^j K
by two routes through degree 3 and enclose the remainder at t = 1/4096.
"""
from collections import defaultdict
from math import factorial

ORDER, DEN_T = 3, 4096
# Each route is a list of positions in the physical sweep, counted from zero.
CASES = (
    ("star", [(0, 3), (0, 1), (0, 4), (0, 2)],
     [1, 2, 3, 4, 0], [(1, 3), (3, 0), (0, 2), (2,)]),
    ("square", [(0, 1), (2, 3), (1, 2), (3, 0), (0, 1)],
     [0, 2, 3, 1], [(0, 2), (1,), (1, 2)]),
    ("chain", [(0, 1), (2, 3), (4, 5), (1, 2), (3, 4)],
     [0, 3, 2, 1, 4, 5], [(0, 3, 1), (1,), (3,), (3, 1, 4), (2,)]),
)


def check(name, sweep, order, routes, q):
    n, m = len(order), len(sweep)
    assert sorted(order) == list(range(n)) and len(routes) == n-1
    words, choices = range(1 << n), range(1 << m)
    # Ising variables along the virtual path, including the fixed endpoints.
    mu = []
    for x in words:
        sign, mass = 1, 1
        for site in order:
            new = -sign if x & (1 << site) else sign
            mass *= q + sign*new
            sign = new
        mu.append(mass)
    edges = [(1 << i) | (1 << j) for i, j in sweep]
    virtual = [(1 << i) | (1 << j) for i, j in zip(order, order[1:])]
    masks = [sum(1 << j for j in path) for path in routes]
    supports = []
    for i, path in enumerate(routes):
        v = order[i]
        assert 1 <= len(path) <= 3 and len(set(path)) == len(path)
        visited = {v}
        for j in path:
            a, b = sweep[j]
            assert v in (a, b)
            v = a ^ b ^ v
            visited.add(v)
        assert v == order[i+1]
        supports.append(visited)

    # Common denominator of each local transition. Check detailed balance
    # against the product weights on each sector of fixed parity.
    D = 2*(q*q+1)

    def weight(x, edge):
        k = x & edge
        return (q+1)**2 if k == 0 else (q-1)**2 if k == edge else q*q+1

    for e in edges + virtual:
        for x in words:
            assert D-weight(x, e) == weight(x ^ e, e)
            assert mu[x]*(D-weight(x, e)) == mu[x ^ e]*(D-weight(x ^ e, e))

    # Enumerate physical flip histories independently for every input.
    def run(x, z):
        w = 1
        for j, e in enumerate(edges):
            if z & (1 << j):
                x ^= e
            w *= weight(x, e)
        return x, w

    table = [[run(x, z) for z in choices] for x in words]
    per_gate = [set(ab) for ab in sweep]
    independent = [(i, j) for i, a in enumerate(supports)
                   for j, b in enumerate(supports[:i]) if not a & b
                   and not any(g & a and g & b for g in per_gate)]
    for i, j in independent:
        for x in words:
            for z in choices:
                first = table[x ^ virtual[i]][z ^ masks[i]][1]
                second = table[x ^ virtual[j]][z ^ masks[j]][1]
                joint = table[x ^ virtual[i] ^ virtual[j]][z ^ masks[i] ^ masks[j]][1]
                assert first*second == table[x][z][1]*joint

    # Direct H^j K, omitting the common denominator D^(m+j).
    K = [[0 for _ in words] for _ in words]
    for x in words:
        row = [int(y == x) for y in words]
        for e in edges:
            row = [weight(y, e)*(row[y]+row[y ^ e]) for y in words]
        K[x] = row
        assert sum(row) == D**m
    for y in words:
        assert sum(mu[x]*K[x][y] for x in words) == D**m*mu[y]
    direct = [K]
    for _ in range(ORDER):
        P = direct[-1]
        direct.append([[sum(weight(x, e)*P[x][y]+(D-weight(x, e))*P[x ^ e][y]
                            for e in virtual) for y in words] for x in words])

    for x in words:
        # Accumulate virtual sequences by their endpoint and XOR mask.
        front = {(x, 0): 1}
        partial = [0 for _ in choices]
        for j in range(ORDER+1):
            lifted = [0 for _ in choices]
            nxt = defaultdict(int)
            for (u, shift), w in front.items():
                for z in choices:
                    y, v = table[u][z ^ shift]
                    assert y == table[x][z][0]
                    lifted[z] += w*v
                if j < ORDER:
                    for e, route in zip(virtual, masks):
                        nxt[u, shift] += w*weight(u, e)
                        nxt[u ^ e, shift ^ route] += w*(D-weight(u, e))
            front = nxt
            row = [0 for _ in words]
            factor = (-1)**j*(DEN_T*D)**(ORDER-j)*(factorial(ORDER)//factorial(j))
            for z, v in enumerate(lifted):
                row[table[x][z][0]] += v
                partial[z] += factor*v
            assert row == direct[j][x]

        # Each fixed-history coefficient at degree j is <= (n-1)^j before
        # division by j!, since the routed physical probability is <= 1.
        # With u=(n-1)t<1 the tail is <= u^(ORDER+1)/((ORDER+1)!*(1-u)).
        scale = D**m * (DEN_T*D)**ORDER * factorial(ORDER)
        assert DEN_T > n-1
        assert min(partial)*DEN_T**ORDER*(DEN_T-n+1)*factorial(ORDER+1) > (
            scale*(n-1)**(ORDER+1))
    print(name, "q", q, "histories", len(words)*len(choices),
          "independent route pairs", len(independent), "passed")

    if name == "star":
        # Alternate the star with a chain in a different order. Check
        # entrywise relative error against the two conditional laws.
        path = [(1 << a) | (1 << b) for a, b in [(1, 0), (3, 4), (0, 3), (2, 1)]]
        norm = {}
        for y in words:
            p = bin(y).count("1") % 2
            norm[p] = norm.get(p, 0) + mu[y]
        for x in words:
            parity = bin(x).count("1") % 2
            row, denom = [int(y == x) for y in words], 1
            for step in range(24):
                for e in (edges if step % 2 == 0 else path):
                    row = [weight(y, e)*(row[y]+row[y ^ e]) for y in words]
                    denom *= D
            for y in words:
                if bin(y).count("1") % 2 != parity:
                    assert row[y] == 0
                else:
                    assert 1000*abs(row[y]*norm[parity]-denom*mu[y]) < denom*mu[y]
        print("alternating star and chain, 24 rounds, relative error below 0.001")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are enabled.")
    print("Degrees 0 to", ORDER, "and positive lifted history weights at t = 1 /", DEN_T)
    for case in CASES:
        for q in (2, 3):
            check(*case, q)
