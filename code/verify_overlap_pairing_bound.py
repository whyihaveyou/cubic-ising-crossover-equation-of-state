"""Exact checks of the finite overlap moments used for the susceptibility slope."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod


def check_window(width, height, coupling_weight):
    size = width * height
    edges = []
    for row in range(height):
        for col in range(width):
            i = row * width + col
            if col + 1 < width:
                edges.append((i, i + 1))
            if row + 1 < height:
                edges.append((i, i + width))

    states = []
    for spins in product((-1, 1), repeat=size):
        matches = sum(spins[i] == spins[j] for i, j in edges)
        states.append((spins, coupling_weight**matches))
    z = sum(weight for _, weight in states)
    windows = [tuple(range(size)), (0, size - 1), tuple(range(0, size, 2))]
    total = 0
    for window in windows:
        histogram = Counter()
        for first, w1 in states:
            for second, w2 in states:
                overlap = sum(first[i] * second[i] for i in window)
                histogram[overlap] += w1 * w2

        b = Fraction(len(window))
        for i, j in combinations(window, 2):
            correlation = Fraction(sum(s[i] * s[j] * w for s, w in states), z)
            b += 2 * correlation**2
        for k in range(1, 7):
            moment = Fraction(sum(q**(2*k) * w for q, w in histogram.items()), z**2)
            pair_count = prod(range(1, 2*k, 2))
            assert moment <= pair_count**2 * b**k
            if k == 1:
                assert moment == b
            total += 1
        assert all(histogram[q] == histogram[-q] for q in histogram)
    return total


if __name__ == "__main__":
    checks = sum(check_window(w, h, r) for w, h in [(2, 2), (3, 2)] for r in (1, 2, 4))
    print(f"Passed {checks} exact overlap moments up to order 12 in 18 windows.")
