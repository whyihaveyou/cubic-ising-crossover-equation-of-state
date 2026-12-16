"""Enumerate mixed field/interface insertions from the pressure manuscript."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product


@lru_cache(maxsize=None)
def energy_counts(width, height, columns, periodic=False, omitted=(), plus=False, pins=()):
    """Use a width-by-one planar strip, with a separate copy in each layer."""
    horizontal = [
        (j * width + col, j * width + col + 1)
        for j in range(height)
        for col in range(width - 1)
    ]
    interface_count = height if periodic else height - 1
    if periodic and height < 3:
        raise ValueError("A periodic stack needs at least three layers")
    vertical = [
        (j * width + col, ((j + 1) % height) * width + col)
        for j in range(interface_count) if j not in omitted
        for col in columns
    ]
    fields = [j * width + col for j in range(height) for col in columns]
    fixed = {j * width + col for j in range(height) for col in pins}
    free = [i for i in range(width * height) if i not in fixed]
    outside = []
    if plus:
        for j in range(height):
            for col in range(width):
                # Both transverse planar neighbours and any missing strip ends.
                exterior_bonds = 2 + int(col == 0) + int(col == width - 1)
                outside.append((j * width + col, exterior_bonds))
    counts = Counter()
    for values in product((-1, 1), repeat=len(free)):
        spins = [1] * (width * height)
        for i, sign in zip(free, values):
            spins[i] = sign
        plane_energy = sum(spins[i] * spins[j] for i, j in horizontal)
        plane_energy += sum(spins[i] * number for i, number in outside)
        bond_energy = sum(spins[i] * spins[j] for i, j in vertical)
        field_energy = sum(spins[i] for i in fields)
        counts[plane_energy, bond_energy, field_energy] += 1
    return counts


def partition(counts, interplane, field):
    # exp(K)=2. All remaining Boltzmann factors are also exact rationals.
    planar, interplane, field = map(Fraction, (2, interplane, field))
    return sum(
        multiplicity * planar**p * interplane**v * field**s
        for (p, v, s), multiplicity in counts.items()
    )


def ratio(counts, interplane, field):
    return partition(counts, interplane, field) / partition(counts, 1, 1)


def check_periodic_height():
    cases = 0
    for slab_height in (2, 3):
        width, total = 2, 2 * slab_height
        columns = tuple(range(width))
        periodic = energy_counts(width, total, columns, periodic=True)
        for offset in range(slab_height):
            omitted = tuple(range(offset, total, slab_height))
            cut = energy_counts(width, total, columns, periodic=True, omitted=omitted)
            for field in (Fraction(3, 4), 1, Fraction(4, 3)):
                # The omission changes only the interplane term in (14).
                retained = ratio(cut, 2**slab_height, field)
                assert ratio(periodic, 2 ** (slab_height - 1), field) <= retained
                assert retained <= ratio(periodic, 2**slab_height, field)
                cases += 1
        mid = ratio(periodic, 4, 3)
        assert mid**2 <= ratio(periodic, 1, 9) * ratio(periodic, 16, 1)
    return cases


def check_annular_sources():
    cases = 0
    for height in (2, 3, 4):
        width, grid = 3, (1,)
        whole = energy_counts(width, height, (0, 1, 2), plus=True)
        core = energy_counts(width, height, (0,), plus=True)
        whole_pinned = energy_counts(width, height, (0, 1, 2), plus=True, pins=grid)
        core_pinned = energy_counts(width, height, (0,), plus=True, pins=grid)
        cell = energy_counts(1, height, (0,), plus=True)
        pair = energy_counts(1, 2, (0,), plus=True)
        single = energy_counts(1, 1, (0,), plus=True)
        for vertical, field in ((2, 3), (3, 2), (Fraction(5, 4), Fraction(7, 5))):
            increment = partition(whole, vertical, field) / partition(core, vertical, field)
            pinned_increment = (
                partition(whole_pinned, vertical, field)
                / partition(core_pinned, vertical, field)
            )
            assert increment <= pinned_increment
            cell_ratio = ratio(cell, vertical, field)
            grid_factor = vertical ** (height - 1) * field**height
            assert pinned_increment == grid_factor * cell_ratio
            pair_ratio = ratio(pair, vertical**3, 1)
            field_ratio = ratio(single, 1, field**3)
            assert cell_ratio**3 <= pair_ratio ** (height - 1) * field_ratio**height
            cases += 1
    return cases


if __name__ == "__main__":
    height_cases = check_periodic_height()
    annular_cases = check_annular_sources()
    print(f"Passed {height_cases} periodic height comparisons and 2 joint convexity checks.")
    print(f"Passed {annular_cases} pinning, grid factorization and three-factor Holder checks.")
