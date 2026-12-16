# Magnetic response of weakly coupled near-critical Ising planes


[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25263757.svg)](https://doi.org/10.5281/zenodo.25263757)
**Manuscript revised 22 November 2026.** Author: Zhongpu Qiu.

## Main results

A stack of square planes with planar coupling `K_sq + x a`, vertical coupling `λ a^{7/4}` and uniform field `y a^{15/8}`, each pressure taken in the three-dimensional thermodynamic limit. Let `C_x` be the integrated disordered planar spin two-point function.

1. **Existence of the scaling function.** For some `r_χ > 1`, the excess pressure over uncoupled zero-field planes, divided by `a²`, converges locally uniformly for `x < 0`, `0 ≤ 2 λ C_x ≤ r_χ` and real `y`. In the open region `2 λ C_x < r_χ`, the first two field derivatives converge through zero field and the limiting curvature equals the scaled susceptibility (in particular on the earlier sufficient surface `2 λ C_x = 1`).
2. **Homogeneity.** The limit `Ψ(x, λ, y)` satisfies `Ψ(x, λ, y) = d² Ψ(x/d, λ/d^{7/4}, y/d^{15/8})`.
3. **Convexity and analyticity.** The pressure is jointly convex in `(λ, y)` at fixed `x` and analytic in the field on either open half-plane at fixed real `x, λ`; joint convexity including `x` fails on the decoupling plane.
4. **Interplane correction.** The quadratic interplane correction to the scaled susceptibility lies strictly between `2 C_x³` and `4 C_x³`; the upper gap follows from a planar fourth-cumulant integral.

## Contents

- `paper/PAPER.md` — manuscript
- `reviews/` — stage audits and independent reviews
- `code/` — exact verification scripts (9 modules)

## Reproducibility

All verification scripts use exact rational arithmetic where applicable.
