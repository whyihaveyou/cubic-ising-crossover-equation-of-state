"""Check the planar sign criterion and the rational form-factor bound."""

from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "critical_slab_pressure_20261118"))
from verify_ordered_layer_pressure_expansion import perron_log


def check_ring(size, bond_ratio, field_ratio):
    states = list(product((-1, 1), repeat=size))
    weights = [
        bond_ratio ** sum(a == b for a, b in zip(row, row[1:] + row[:1]))
        * field_ratio ** sum(a == 1 for a in row)
        for row in states
    ]
    partition = sum(weights)

    def moment(*sites):
        return Fraction(sum(w * prod(row[i] for i in sites) for w, row in zip(weights, states)), partition)

    m = moment(0)
    cov = [[moment(i, j) - m*m for j in range(size)] for i in range(size)]
    susceptibility = sum(cov[0])
    H = Q = V = Fraction(0)
    for i, j in product(range(size), repeat=2):
        h = m**3 + m*(cov[0][i] + cov[0][j] + cov[i][j]) - moment(0, i, j)
        assert 0 <= h <= m*(cov[0][j] + cov[i][j])
        H += h
        Q += cov[0][i]*h
        V += h*h
    assert Q <= 2*m*susceptibility**2 and V <= 2*m*Q
    overlaps = [[sum(x*y for x, y in zip(a, b)) for a in states] for b in states]
    cubic = perron_log(weights, overlaps, 3)[3] / size
    assert cubic == 4*m*m*susceptibility**2 - Fraction(4, 3)*m**3*H - 2*m*Q + V/6

    v3 = m*H/susceptibility**2
    scaled = cubic / (m*susceptibility)**2
    assert -Fraction(4, 3)*v3 <= scaled <= 4-Fraction(4, 3)*v3-5*Q/(3*m*susceptibility**2)
    if v3 >= 3:
        assert cubic < 0
    return v3, cubic


def main():
    values = [check_ring(size, bonds, field) for size in (1, 2, 3, 4)
              for bonds, field in ((2, 2), (3, 3), (4, 5), (2, 16))]
    assert min(c for _, c in values) < 0 < max(c for _, c in values)
    assert min(r for r, _ in values) < 3 < max(r for r, _ in values)

    pi_lower, e_upper = Fraction(157, 50), Fraction(68, 25)
    tail_ratio = (e_upper/(2*pi_lower))**2
    integral_upper = (1/(96*pi_lower) + 1/(48*pi_lower**3)
                      + Fraction(729, 51840)/(pi_lower**5*(1-tail_ratio)))
    assert integral_upper < Fraction(81, 20000)
    assert 3*Fraction(81, 20000)**2 == Fraction(19683, 400000000)
    coeff = (-1, 3, -3, 1)
    assert [sum(w*k**n for k, w in enumerate(coeff)) for n in range(4)] == [0, 0, 0, 6]
    assert sum(abs(w)*k**4 for k, w in enumerate(coeff)) == 132
    print("Passed 16 exact Perron and planar comparisons, the rational threshold, and the forward difference.")


if __name__ == "__main__":
    main()
