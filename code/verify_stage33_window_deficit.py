"""Rational checks for the local susceptibility deficit and its explicit margin."""

from fractions import Fraction as F
from itertools import product
from math import factorial

from verify_stage30_strict_susceptibility import log_bounds, solve


def scaled_log(value):
    power = 0
    while value >= 2:
        value /= 2
        power += 1
    low, high = log_bounds(value)
    log2_low, log2_high = log_bounds(F(2))
    return power * log2_low + low, power * log2_high + high


def arctan_interval(x):
    terms = [(-1)**k * x**(2*k+1) / (2*k+1) for k in range(6)]
    return sum(terms), sum(terms[:-1])


def planar_constants():
    l5, u5 = arctan_interval(F(1, 5))
    l239, u239 = arctan_interval(F(1, 239))
    pi_lo = 16*l5 - 4*u239
    pi_hi = 16*u5 - 4*l239
    assert F(157, 50) < pi_lo < pi_hi < F(22, 7)
    n = 256
    harmonic = sum(F(1, k) for k in range(1, n+1))
    gamma_lo = harmonic - scaled_log(F(n+1))[1]
    gamma_hi = harmonic - scaled_log(F(n))[0]
    assert F(57, 100) < gamma_lo < gamma_hi < F(58, 100)
    log_2pi_lo = scaled_log(2*pi_lo)[0]
    assert log_2pi_lo > F(183, 100)
    # Lower bound for -zeta'(2) from the n=2 term and the integral on [3, infinity).
    zeta2_hi = pi_hi**2 / 6
    zeta2_logder_lo = (scaled_log(F(2))[0]/4 + (1+scaled_log(F(3))[0])/3)/zeta2_hi
    assert zeta2_logder_lo > F(1, 2)
    assert log_2pi_lo - 1 + gamma_lo + zeta2_logder_lo > F(19, 10)
    assert 2*F(9, 10)**6 > 1
    assert sum(F(19, 40)**k / factorial(k) for k in range(4)) > F(8, 5)
    critical_amplitude_hi = F(9, 10) * F(5, 8)
    assert critical_amplitude_hi == F(9, 16)

    side = F(1, 25)
    box = F(1, 2000)
    lo, hi = F(39, 1000), F(3, 50)
    assert (side-lo)**2 > 2*box**2
    assert hi**2 > 2*(side+box)**2
    spin_lo = F(23, 25)
    assert (scaled_log(2/hi)[0]-gamma_hi)/pi_hi > spin_lo
    geometry_hi = F(100, 13)
    assert geometry_hi**2 == F(3, 2)*hi/lo**2
    truncated_lo = 3*spin_lo**2 - critical_amplitude_hi**2 * geometry_hi
    assert truncated_lo > F(1, 10)
    assert spin_lo * truncated_lo > F(1, 20)
    omega_lo = F(1, 10**28)
    assert box**8/20 > omega_lo

    mass_hi, square_norm_hi, numerator_hi = 10, 7, 20
    assert 2*pi_hi*critical_amplitude_hi*(F(4, 7)+2) < mass_hi
    assert 2*pi_hi*critical_amplitude_hi**2 * 2 / F(3, 2) < square_norm_hi
    rho, seed = F(1, 20), F(1, 10**18)
    denominator = 1-(rho*mass_hi)**2
    exponent = rho**2 * square_norm_hi / (2*denominator)
    assert exponent < 1 and mass_hi/denominator/(1-exponent) < numerator_hi
    assert seed < rho and 2*seed*mass_hi < F(1, 2)
    remainder_hi = numerator_hi*(seed/rho)**4
    delta = seed**2*omega_lo/4
    assert remainder_hi < delta
    assert delta/(4*mass_hi) > F(1, 10**67)
    print("Planar bounds: amplitude < 9/16, pair > 23/25, four-spin defect > 1/10.")
    print("Integrated defect > 10^-28; final dimensionless margin > 10^-67.")


def spin_matrix(edges):
    states = tuple(product((-1, 1), repeat=6))
    horizontal = ((0, 1), (2, 3), (4, 5))
    weights = [
        2**sum(s[i] == s[j] for i, j in horizontal)
        * F(6, 5)**sum(s[i] == s[j] for i, j in edges)
        for s in states
    ]
    total = sum(weights)
    return [
        [sum(w*s[i]*s[j] for w, s in zip(weights, states)) / total for j in range(6)]
        for i in range(6)
    ]


def comparison(base, edges, t):
    adjacency = [[F((i, j) in edges or (j, i) in edges) for j in range(6)] for i in range(6)]
    g_a = [[sum(base[i][k]*adjacency[k][j] for k in range(6)) for j in range(6)]
           for i in range(6)]
    assert t*max(map(sum, g_a)) < 1
    return solve([[F(i == j)-t*g_a[i][j] for j in range(6)] for i in range(6)], base)


def localized_matrix_check():
    # Actual vertical coupling is log(6/5)/2.  The difference of the two
    # resolvents at equal coupling counts walks using at least one added edge,
    # so evaluating that difference at a rational lower endpoint is rigorous.
    edges = ((0, 2), (1, 3), (2, 4), (3, 5))
    low_t = log_bounds(F(6, 5))[0]/2
    base = spin_matrix(())
    full = spin_matrix(edges)
    full_upper = comparison(base, edges, low_t)
    checks = 0
    for mask in range(1 << len(edges)):
        patch = tuple(edge for index, edge in enumerate(edges) if mask & (1 << index))
        actual = spin_matrix(patch)
        upper = comparison(base, patch, low_t)
        for i, j in product(range(6), repeat=2):
            assert full_upper[i][j]-upper[i][j] >= full[i][j]-actual[i][j]
            checks += 1
    print(f"Localized matrix difference: {checks} exact entry checks on 16 edge subsets.")


if __name__ == "__main__":
    planar_constants()
    localized_matrix_check()
    print("PASS")
