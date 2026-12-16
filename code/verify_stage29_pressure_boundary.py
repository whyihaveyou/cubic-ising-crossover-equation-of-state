"""Finite checks for the signed tile and interface estimates in the boundary audit."""

from fractions import Fraction
from itertools import product
from math import prod


STATES = tuple(product((-1, 1), repeat=4))
EDGES = ((0, 1), (0, 2), (1, 3), (2, 3))
PAIRS = tuple(product(range(4), repeat=2))
MASK_PRODUCTS = tuple(
    tuple(prod(spin[i] for i in range(4) if mask >> i & 1) for mask in range(16))
    for spin in STATES
)


def profile_weights(profile):
    # exp(2K)=2. Exterior bonds at each corner contribute their signed excess.
    weights = []
    for spin in STATES:
        equal = sum(spin[i] == spin[j] for i, j in EDGES)
        for s, h in zip(spin, profile):
            if s * h > 0:
                equal += abs(h)
        weights.append(2**equal)
    return weights


def products_by_mask(weights):
    return [
        sum(weight * monomials[mask] for weight, monomials in zip(weights, MASK_PRODUCTS))
        for mask in range(16)
    ]


def check_signed_tiles():
    plus_weights = profile_weights((2, 2, 2, 2))
    z_plus = sum(plus_weights)
    plus_moments = products_by_mask(plus_weights)
    total = 0
    # The signs of the two pins at a corner, either of which may be absent,
    # determine a tilt in {-2,-1,0,1,2}. Equal tilts give the same marginal.
    for profile in product(range(-2, 3), repeat=4):
        weights = profile_weights(profile)
        z = sum(weights)
        for value, upper in zip(products_by_mask(weights), plus_moments):
            assert abs(value) * z_plus <= upper * z
            total += 1
    q = [Fraction(plus_moments[(1 << i) ^ (1 << j)], z_plus) for i, j in PAIRS]
    squared_sum = sum(value**2 for value in q)
    linear_sum = sum(q)

    for k in range(1, 7):
        wick = prod(range(1, 2 * k, 2))
        one_moment = sum(
            Fraction(w, z_plus) * sum(spin) ** (2 * k)
            for w, spin in zip(plus_weights, STATES)
        )
        overlap_moment = sum(
            Fraction(wa * wb, z_plus**2)
            * sum(s * t for s, t in zip(spin_a, spin_b)) ** (2 * k)
            for wa, spin_a in zip(plus_weights, STATES)
            for wb, spin_b in zip(plus_weights, STATES)
        )
        assert one_moment <= wick * linear_sum**k
        assert overlap_moment <= wick**2 * squared_sum**k
    print(f"{total} signed-boundary moment comparisons on the two-by-two tile.")
    print("Six even field moments and six even overlap moments through order twelve.")
    print(f"Exact squared and linear two-point sums: {squared_sum}, {linear_sum}.")


def check_interface_factors():
    weights = profile_weights((0, 0, 0, 0))
    z = sum(weights)
    # Exponential factors have been divided by their all-plus values. The
    # deterministic normalization cancels from both Cauchy-Schwarz estimates.
    vertical_ratio = Fraction(8, 9)
    field_ratio = Fraction(4, 5)
    v_factor = [
        [vertical_ratio ** sum(x != y for x, y in zip(a, b)) for b in STATES]
        for a in STATES
    ]
    h_factor = [field_ratio ** spin.count(-1) for spin in STATES]
    mixed = full_vertical = full_field = 0
    for i, j, k in product(range(len(STATES)), repeat=3):
        w = weights[i] * weights[j] * weights[k]
        v = v_factor[i][j] * v_factor[j][k]
        h = h_factor[i] * h_factor[j] * h_factor[k]
        mixed += w * v * h
        full_vertical += w * v**2
        full_field += w * h**2
    assert mixed**2 <= full_vertical * full_field
    pair_4 = sum(
        weights[i] * weights[j] * v_factor[i][j] ** 4
        for i, j in product(range(len(STATES)), repeat=2)
    )
    assert full_vertical <= z * pair_4
    one_field = sum(w * h**2 for w, h in zip(weights, h_factor))
    assert full_field == one_field**3
    assert (mixed / z**3) ** 4 <= (pair_4 / z**2) ** 2 * (one_field / z) ** 6
    print("Three-layer Cauchy-Schwarz constants checked on 4096 spin configurations.")


if __name__ == "__main__":
    check_signed_tiles()
    check_interface_factors()
    print("PASS")
