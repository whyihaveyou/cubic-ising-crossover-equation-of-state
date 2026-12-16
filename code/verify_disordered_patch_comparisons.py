"""Exact finite-graph checks for the disordered pressure patch comparisons."""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod


def spin_moments(sites, bonds, fields):
    """Weights are integer pairs for equal/opposite spins or a positive/negative site."""
    weights = []
    parities = [bin(signs).count("1") % 2 for signs in range(1 << len(sites))]
    for signs in range(len(parities)):
        weight = prod(pair[parities[signs & mask]] for mask, pair in bonds)
        weight *= prod(pair[int(bool(signs & mask))] for mask, pair in fields)
        weights.append(weight)
    total = sum(weights)

    @lru_cache(maxsize=None)
    def moment(mask):
        return Fraction(
            sum(w if parities[s & mask] == 0 else -w for s, w in enumerate(weights)),
            total,
        )

    return moment


def check_graph(shape):
    sites = list(product(*(range(n) for n in shape)))
    masks = {u: 1 << k for k, u in enumerate(sites)}
    vertical = []
    planar = []
    for u in sites:
        for axis in range(3):
            v = tuple(t + int(i == axis) for i, t in enumerate(u))
            if v not in masks:
                continue
            edge = (masks[u], masks[v])
            if axis == 2:
                vertical.append(edge)
            else:
                planar.append((edge[0] ^ edge[1], (2, 1)))

    patch = [u for u in sites if u[0] == 0 and u[2] > 0]
    field_shapes = [patch, sites[::2], sites]
    comparison_count = 0
    for assignment in range(3):
        bonds = planar.copy()
        for k, (u, v) in enumerate(vertical):
            ratio = (3, 2)
            if assignment == 1 and k % 2 == 0:
                ratio = (1, 1)
            if assignment == 2 and k % 2:
                ratio = (4, 3)
            bonds.append((u ^ v, ratio))
        g0 = spin_moments(sites, bonds, [])
        for u, v in vertical:
            for i, j in vertical:
                covariance = g0(u ^ v ^ i ^ j) - g0(u ^ v) * g0(i ^ j)
                upper = g0(u ^ i) * g0(v ^ j) + g0(u ^ j) * g0(v ^ i)
                assert 0 <= covariance <= upper
                comparison_count += 1
        for support in field_shapes:
            gh = spin_moments(sites, bonds, [(masks[u], (3, 2)) for u in support])
            for u, v in vertical:
                assert 0 <= gh(u ^ v) - g0(u ^ v) <= gh(u) * gh(v)
                comparison_count += 1
            for u, v in product(masks.values(), repeat=2):
                assert 0 <= gh(u ^ v) - gh(u) * gh(v) <= g0(u ^ v)
                comparison_count += 1
    return comparison_count


def check_overlap_fractions(n, h):
    block = set(product(range(n), range(n), range(h)))
    count = 0
    for i, j, k in product(range(-n, n + 1), range(-n, n + 1), range(-h, h + 1)):
        matching = sum((x + i, y + j, z + k) in block for x, y, z in block)
        predicted = max(0, n - abs(i)) * max(0, n - abs(j)) * max(0, h - abs(k))
        assert matching == predicted
        loss = 1 - Fraction(matching, len(block))
        assert loss <= 2 * Fraction(max(abs(i), abs(j)), n) + Fraction(abs(k), h)
        count += 1
    return count


if __name__ == "__main__":
    comparisons = sum(check_graph(shape) for shape in [(2, 1, 3), (2, 2, 2)])
    translations = sum(check_overlap_fractions(n, h) for n, h in [(2, 1), (3, 3)])
    print(f"Passed {comparisons} rational field and bond comparisons.")
    print(f"Passed {translations} overlap counts and boundary-loss bounds.")
