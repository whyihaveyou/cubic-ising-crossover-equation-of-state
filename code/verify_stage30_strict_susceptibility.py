"""Finite checks of the fourth-cumulant and restarted susceptibility estimates."""

from fractions import Fraction as F
from itertools import product
from math import prod


def square_check():
    states = tuple(product((-1, 1), repeat=4))
    edges = ((0, 1), (1, 2), (2, 3), (3, 0))
    weights = [2 ** sum(s[i] == s[j] for i, j in edges) for s in states]
    z = sum(weights)

    def mean(marks):
        return F(sum(w * prod(s[i] for i in marks) for w, s in zip(weights, states)), z)

    g = [[mean((i, j)) for j in range(4)] for i in range(4)]
    q_sum = defect_sum = F(0)
    for i, j, k, l in product(range(4), repeat=4):
        q = g[i][j]*g[k][l] + g[i][k]*g[j][l] + g[i][l]*g[k][j] - mean((i,j,k,l))
        assert 0 <= q <= 2*g[i][j]*g[k][l]
        q_sum += q
        defect_sum += g[k][l] * q

    variance = F(sum(w * sum(s)**2 for w, s in zip(weights, states)), z)
    fourth = F(sum(w * sum(s)**4 for w, s in zip(weights, states)), z)
    assert variance == sum(map(sum, g))
    assert q_sum == 3*variance**2 - fourth
    c = variance/4
    defect = defect_sum/4
    assert q_sum**2 <= 2*4**3*variance*defect
    assert 0 < 2*c**3-defect < 2*c**3
    print("256 ordered truncated four-point tests, including coincident sites.")
    print(f"Square variance {variance}, negative fourth cumulant {q_sum}, defect {defect}.")

    # All logarithm comparisons use rational bounds. At real y=log(r),
    # the magnetization moment generating function is itself rational.
    for r in (F(9,8), F(5,4), F(4,3)):
        mgf = sum(w * r**sum(s) for w, s in zip(weights, states)) / z
        y_lo, y_hi = log_bounds(r)
        f_lo, f_hi = log_bounds(mgf)
        assert f_hi <= variance*y_lo**2/2
        assert variance*y_hi**2/2 - f_lo <= q_sum*y_lo**4/24
    print("Three rational enclosures for the Lee–Yang fourth-cumulant remainder.")


def log_bounds(value):
    assert value >= 1
    u = (value-1)/(value+1)
    terms = 28
    lower = 2*sum(u**(2*k+1)/(2*k+1) for k in range(terms))
    tail = 2*u**(2*terms+1)/((2*terms+1)*(1-u*u))
    return lower, lower+tail


def correlations(vertical):
    edges = ((0,1),(2,3),(4,5))
    v_edges = ((0,2),(2,4),(1,3),(3,5))
    states = tuple(product((-1,1), repeat=6))
    weights = [
        2**sum(s[i] == s[j] for i,j in edges)
        * vertical**sum(s[i] == s[j] for i,j in v_edges)
        for s in states
    ]
    z = sum(weights)
    return [
        [sum(w*s[i]*s[j] for w,s in zip(weights,states))/z for j in range(6)]
        for i in range(6)
    ]


def solve(matrix, right):
    rows = [a+b for a,b in zip(matrix, right)]
    n = len(rows)
    for col in range(n):
        pivot = next(j for j in range(col,n) if rows[j][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        rows[col] = [value/rows[col][col] for value in rows[col]]
        for j in range(n):
            if j != col:
                factor = rows[j][col]
                rows[j] = [x-factor*y for x,y in zip(rows[j],rows[col])]
    return [row[n:] for row in rows]


def restart_check():
    vertical_pairs = {(0,2),(2,4),(1,3),(3,5)}
    adj = [[int(tuple(sorted((i,j))) in vertical_pairs) for j in range(6)] for i in range(6)]
    tests = 0
    for first, second in ((F(11,10),F(28,25)), (F(6,5),F(49,40))):
        base = correlations(first)
        target = correlations(second)
        # The coupling increment is log(second/first)/2 <= b.
        b = (second/first-1)/2
        ga = [[sum(base[i][k]*adj[k][j] for k in range(6)) for j in range(6)]
              for i in range(6)]
        assert b*max(map(sum,ga)) < 1
        matrix = [[F(i==j)-b*ga[i][j] for j in range(6)] for i in range(6)]
        upper = solve(matrix,base)
        for i,j in product(range(6), repeat=2):
            assert sum(matrix[i][k]*upper[k][j] for k in range(6)) == base[i][j]
            assert base[i][j] <= target[i][j] <= upper[i][j]
            tests += 1
    print(f"{tests} two-point entries checked against exact rational restarted resolvents.")


if __name__ == '__main__':
    square_check()
    restart_check()
    print("PASS")
