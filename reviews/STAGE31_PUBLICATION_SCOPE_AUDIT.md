# Stage 31 publication and quantifier audit

**Date:** 2026-11-22  
**Audited manuscript:** `PAPER.md` (SHA-256 `be2c051e2153bb9a3150c9cd644e67c1c49da9ed52c1f42e76e44599e26b6835`)  
**Purpose:** decide which statements can be presented as an independent paper, while preserving the distinction between a proved crossover result, external inputs, and the unresolved isotropic three-dimensional problem.

## Executive decision

The manuscript can be presented as an independent partial-result paper on the weakly coupled stack of square-lattice Ising planes. Its paper-level theorem is the strict disordered crossover result for fixed (x<0), together with the susceptibility expansion at decoupling and the existential enlargement (r_\chi>1). The result is conditional on the explicitly cited planar scaling and correlation theorems, in the ordinary mathematical sense that those published theorems are used as inputs.

The manuscript does **not** provide the isotropic three-dimensional Ising free energy, an exact three-dimensional critical point, a full equation of state, or a proof or disproof of general three-dimensional integrability. The conditional full-range theorem remains an outlook statement.

## Claim classification

| Manuscript item | Publication status | Exact scope that must remain in the paper |
|---|---|---|
| Fixed-mesh pressure and free/periodic boundary agreement | Proved from finite-volume surface estimates | Rectangular boxes with every side tending to infinity at fixed couplings |
| Proposition A and Theorem 2 | Proved using the cited planar inputs and lattice inequalities | Fixed (x<0), real (y), (lambda\ge0), (2\lambda C_x<1); the condition is sufficient, not a phase-boundary equality |
| Proposition A.1 | Proved in the stated joint limit | Fixed (x<0), zero field, (a\downarrow0) and (\lambda\downarrow0) at arbitrary relative rate; it gives a second difference coefficient, not a separately proved (\partial_\lambda^2\mathcal X) theorem |
| Theorem 2.3 | Proved pressure extension through the sufficient-boundary surface | Closed strip (0\le2\lambda C_x\le1), with nonzero-field derivatives away from (y=0); sequences approaching the boundary may lie on the outside of the strict strip |
| Theorem 2.4 | Proved existential strict enlargement | There is an (r_\chi>1), independent of (x<0), with zero-field curvature and first two field derivatives controlled only on the open region (2\lambda C_x<r_\chi). The pressure and nonzero-field statements may be extended to the outer face; no numerical value of (r_\chi-1) is certified |
| Proposition B | Proved representation and one-sided expansion | Equal ordered square layers, zero field, (x>0), small scaled interplane coupling; the sign and nonvanishing of (I_3) remain open |
| Conditional Theorem 1 | Conditional only | Source domination, horizontal-boundary comparison, area/height exchanges, and thermal continuity are assumptions outside the proved strict disordered theorem |
| Isotropic bulk free energy and critical point | Open | (x=0) and the isotropic three-dimensional model are outside the theorem |

The finite enumeration programs are arithmetic checks. They do not replace any infinite-volume estimate or planar scaling theorem.

## Thermodynamic and mesh quantifiers

The order of limits is part of the result and should be stated in the abstract or theorem statement:

1. For each fixed (a>0), (K_a,t_a,H_a), and finite rectangular volume, form the usual Ising partition function.
2. Take the three-dimensional thermodynamic pressure limit with all horizontal and vertical side lengths tending to infinity. Horizontal free, periodic, and the tiled boundary conventions agree after a surface-bond estimate. Open top and bottom are used in intermediate finite-height stacks, and the height limit is taken before the mesh limit.
3. Subtract (p_2(K_a,0)) at the same temperature. This removes the entire uncoupled planar background, including its singular temperature dependence.
4. Take (a\downarrow0) with (x,lambda,y) fixed. In Proposition A.1, (\lambda\downarrow0) is simultaneous with (a\downarrow0) and may have any relative rate. In the pressure theorem, the thermodynamic limit always precedes the mesh limit.

The finite-window proofs first keep the physical window and the number of layers fixed, use the independent planar reference state, and then send horizontal area and height to infinity. This order must not be silently replaced by a simultaneous finite-size scaling limit.

## Boundary and state conventions

- For (x<0), each reference plane is the unique zero-field disordered state, represented by the free positive-mass branch after the stated planar dual identification.
- The susceptibility and pressure comparisons use free and exterior-plus planar boundary laws. The plus law is an upper comparison, not the physical zero-field state in the disordered region.
- In the ordered supplement, (x>0) uses the plus or minus pure planar state at zero field. This is a separate one-sided result.
- The field is uniform and real in the main theorem. Holomorphy is asserted only on the open half-planes (\operatorname{Re}y>0) and (\operatorname{Re}y<0), and fixed-order field derivatives are claimed away from (y=0) on the boundary extension.
- (t_c(K)=\inf\{t\ge0:m_+(K,t)>0\}) is the vertical ordering threshold used in the anisotropic corollary. It is not the isotropic cubic critical coupling.

## External inputs that must remain visibly cited

The manuscript's deductions use, among others, planar near-critical two-point and multipoint scaling (Park and Chelkak--Izyurov--Mahfouf), FK one-arm and exponential-tail estimates (Duminil-Copin--Manolescu and Duminil-Copin--Hongler--Nolin), GKS/GHS/Lebowitz inequalities, Aizenman random-current identities, Lee--Yang/Newman bounds, and the anisotropic susceptibility comparison of Borel and coauthors. The project verification scripts check rational finite graphs and finite-window coefficients only. They do not independently reprove these sources.

The use of the positive-mass free branch and the axial-spacing normalization is a genuine convention that must be kept in any submission. A reader should not be left to infer that the duality identification is an exact equality at (x=0); it is used here for fixed (x<0) separated marks.

## Independent-paper candidates

### Candidate A: the strict disordered crossover paper

Propositions A and A.1, Theorems 2, 2.3, and 2.4 form one coherent paper. The title and abstract should say “weakly coupled near-critical square-lattice Ising planes” or equivalent. The principal claims are a full thermodynamic pressure limit in a strict sufficient region, field differentiability through zero there, the quadratic susceptibility response

\[
2C_x^3 < 2C_x^3+D_x < 4C_x^3,
\]

and the existential improvement (r_\chi>1). The last inequality is a theorem about the scaling crossover and does not identify the actual phase boundary.

### Candidate B: a short response note

Proposition A.1 can be extracted as a short note if the joint-limit statement, the continuum four-spin integral, the two strict inequalities for (D_x), and the lattice-to-continuum collision estimate are retained together. The note must not claim a numerical value of (D_x/C_x^3), differentiability of (\mathcal X) at (lambda=0), or a three-dimensional isotropic exponent.

Proposition B is better kept as a supplement or a separate conditional-sign note. The representation is rigorous on its stated ordered path, but a sign claim would require the unproved (v_3\ge3) input.

## Explicit exclusions from the abstract and conclusion

Do not call (2\lambda C_x=1) the phase boundary. Do not call (r_\chi>1) a numerical margin. Do not call the pressure limit a closed-form free energy. Do not infer an isotropic (K_c), a three-dimensional critical exponent, or integrability from the anisotropic crossover theorem. Keep the sentence that the isotropic bulk free energy, exact three-dimensional critical point, and general integrability remain open.

## Reproducibility

The focused arithmetic replay for the Stage 30 extension is:

```sh
cd /Users/qzp/GPT摘果器/ising3d-strict-solution
python3 -B work/manuscripts/equation_of_state/verify_stage30_strict_susceptibility.py
```

The Stage 29 boundary replay and the Stage 28 quadratic-response replay are:

```sh
python3 -B work/manuscripts/equation_of_state/verify_stage29_pressure_boundary.py
python3 -B work/manuscripts/equation_of_state/verify_stage28_publication_audit.py
```

The text-and-quantifier assertions for this audit are checked by:

```sh
python3 -B work/manuscripts/equation_of_state/verify_stage31_publication_audit.py
```

This audit intentionally makes no edit to `PAPER.md`; the archived pre-Stage-30 manuscript remains available for byte-level comparison.
