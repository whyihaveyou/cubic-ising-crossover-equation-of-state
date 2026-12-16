#!/usr/bin/env python3
"""Check shell coefficients and the planar return term by two exact computations."""

from fractions import Fraction
from itertools import product
from math import factorial


def layer_coefficients():
    """Enumerate free vertical ends at heights -3 and 3, two spins per plane."""
    layers = 7
    middle = 3
    order = 4
    denominator = [0] * (order + 1)
    numerators = [[0] * (order + 1) for _ in range(4)]
    for spins in product((-1, 1), repeat=2 * layers):
        # A horizontal edge has exp(2K)=2. Common factors cancel.
        weight = 2 ** sum(spins[2*j] == spins[2*j+1] for j in range(layers))
        vertical = sum(a*b for a, b in zip(spins, spins[2:]))
        for degree in range(order + 1):
            term = weight * vertical ** degree
            denominator[degree] += term
            for distance in range(4):
                left = 2 * (middle + distance)
                shell_sum = spins[left] + spins[left+1]
                numerators[distance][degree] += term * spins[2*middle] * shell_sum

    def taylor(moments):
        return [Fraction(v, denominator[0] * factorial(j)) for j, v in enumerate(moments)]

    partition = taylor(denominator)
    assert denominator[0] == 6 ** layers
    output = []
    for numerator in numerators:
        coefficients = []
        for degree, value in enumerate(taylor(numerator)):
            value -= sum(partition[i] * coefficients[degree-i] for i in range(1, degree+1))
            coefficients.append(value)
        output.append(coefficients)
    return output


def planar_return():
    """Compute the two-interface second-order return from one two-spin plane."""
    weights = {spins: 1 + int(spins[0] == spins[1]) for spins in product((-1, 1), repeat=2)}

    def mean(indices):
        total = 0
        for spins, weight in weights.items():
            value = weight
            for i in indices:
                value *= spins[i]
            total += value
        return Fraction(total, sum(weights.values()))

    result = Fraction()
    for z, u, v in product(range(2), repeat=3):
        result += mean((u, v)) * (mean((0, z, u, v)) - mean((0, z)) * mean((u, v)))
    return result


def main():
    rows = layer_coefficients()
    planar_mass = Fraction(4, 3)
    for k, row in enumerate(rows):
        assert not any(row[:k])
        assert row[k] == planar_mass**(k+1)
        assert all(value == 0 for j, value in enumerate(row) if (j-k) % 2)
    measured_return = rows[0][2]
    assert measured_return == planar_return() == Fraction(16, 27)
    full_quadratic = rows[0][2] + 2 * sum(row[2] for row in rows[1:])
    assert full_quadratic == 2*planar_mass**3 + measured_return == Fraction(16, 3)
    print('Spin configurations', 2**14)
    print('Leading coefficients by layer', ', '.join(str(row[k]) for k, row in enumerate(rows)))
    print('Return coefficient', measured_return)
    print('Total quadratic coefficient', full_quadratic)
    print('PASS')


if __name__ == '__main__':
    main()
