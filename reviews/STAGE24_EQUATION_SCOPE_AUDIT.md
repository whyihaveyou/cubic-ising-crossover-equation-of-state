# Equation-of-state manuscript scope audit

**Audit date:** 2026-11-22  
**Audited file:** `work/manuscripts/equation_of_state/PAPER.md`  
**Reference audits:** `STAGE20_REFEREE_AUDIT.md`, `STAGE21_LIMIT_AUDIT.md`, `STAGE19_DISORDERED_WINDOW_INDEPENDENT_REVIEW.md`, `STAGE19_LOCAL_WINDOW_MOMENT_REVIEW.md`, `DISORDERED_PATCH_PRESSURE_20261121.md`, and `JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md`.

## Executive classification

The manuscript is a rigorous partial result for a weakly coupled stack of square-lattice Ising planes, conditional on explicitly cited planar scaling theorems and standard ferromagnetic correlation inequalities. It does **not** give the isotropic three-dimensional Ising free energy, the three-dimensional critical point, or a general equation of state. The current `Claim-status declaration` states this boundary correctly. No statement in the audit supports upgrading the work to a closed-form solution or to a proof of three-dimensional integrability.

The central unconditional project theorem is Theorem 2 on the strict disordered set

\[
 \mathcal U=\{(x,\lambda,y):x<0,\ \lambda\ge0,\ 2\lambda C_x<1,\ y\in\mathbb R\}.
\]

The condition \(2\lambda C_x<1\) is a sufficient convergence margin. It is not asserted, and cannot be inferred from the manuscript, to be the phase boundary.

## A. Results that are proved within the stated external-input framework

The following claims have a complete project proof once the cited planar theorems and standard inequalities are accepted.

1. **Fixed-mesh thermodynamic pressure.** At fixed couplings, the pressure exists and free and periodic boundary limits agree after a surface-bond estimate. The pressure is convex in ferromagnetic couplings and even in the uniform field.

2. **Disordered pressure limit.** For fixed \(x<0\), real \(y\), and \(2\lambda C_x<1\), the normalized excess pressure \(P_a(x,\lambda,y)\) converges along the full mesh sequence \(a\downarrow0\). The proof takes the three-dimensional thermodynamic limit first, then the mesh limit, and uses finite horizontal and vertical patches with an error tending to zero as \(L,h\to\infty\).

3. **Disordered susceptibility.** The scaled zero-field susceptibility has a full limit \(\mathcal X(x,\lambda)\) in the same strict domain and obeys
   
   \[
   C_x\le\mathcal X(x,\lambda)\le\frac{C_x}{1-2\lambda C_x}.
   \]

4. **First-order decoupling response.** For fixed \(x<0\),

   \[
   \mathcal X(x,\lambda)=C_x+2\lambda C_x^2+O_x(\lambda^2)
   \]

   as \(\lambda\downarrow0\), with a uniform lattice remainder. The difference quotient is with respect to the same-mesh \(C_a\), and the manuscript correctly does not replace \(C_a\) by \(C_x\) without an additional rate estimate.

5. **Field regularity in the strict domain.** On compact subsets of \(\mathcal U\), pressure and first two field derivatives converge locally uniformly, including through \(y=0\). The centered-field bounds in `STAGE21_LIMIT_AUDIT.md` control the exchange of the mesh limit and the zero-field curvature. The displayed \(O(|y|^2(1+\log(1/|y|))^3)\) estimate is an upper bound only and is not claimed optimal.

6. **Convexity and scaling covariance.** Joint convexity in \((\lambda,y)\) at fixed \(x\), field symmetry, local Lipschitz regularity on \(\mathcal U\), and the exact \(x<0\) rescaling identity follow in the stated domain. The identity does not extend the theorem to \(x=0\), \(x>0\), or \(2\lambda C_x=1\).

7. **Ordered zero-field cubic response.** Proposition B establishes the existence and stated integral representation of the cubic interplane coefficient along the ordered square-lattice thermal path at \(y=0\), subject to its stated one-sided expansion and uniform remainder. The calculation does not determine the sign or nonvanishing of \(I_3\).

## B. External theorem inputs, not new exact solutions

The proof relies on the following external inputs. They are cited as inputs and should remain visibly separate from the manuscript's deductions.

- Near-critical planar Ising two-point and multipoint scaling, including the free positive-mass branch and ordered plus branch, from Park and Chelkak–Izyurov–Mahfouf.
- FK characteristic-length, one-arm, and exponential-tail estimates from Duminil-Copin–Manolescu and Duminil-Copin–Hongler–Nolin.
- Random-current or switching pairing bounds, GKS/Griffiths monotonicity, GHS, Lebowitz inequalities, and Kelly–Sherman comparison inequalities.
- Borel–Procacci–Sanchis–Silva's anisotropic susceptibility comparison for the sufficient geometric-series upper bound.
- The integrability estimate used for collision singularities in the finite-window moment argument.

Acceptance of these inputs gives a rigorous conditional-on-known-theorems result. The finite enumerations in the repository check arithmetic instances and multiplicities. They do not replace the cited infinite-volume or scaling theorems and do not establish a numerical value of the scaling function.

## C. Conditional or unresolved statements

The following claims must remain visibly conditional or open.

1. **Conditional Theorem 1.** The proposed full three-variable pressure limit outside the strict disordered domain still assumes source domination, horizontal boundary comparison, area/height limit exchanges, and thermal continuity. It is not a proved theorem for the full parameter range.

2. **Ordered nonzero-field response.** The ordered regime at \(y\ne0\), including a full three-variable equation of state, remains conditional.

3. **Boundary of the strict domain.** The line \(2\lambda C_x=1\) is where this proof loses its spectral margin. The manuscript gives no phase-boundary equality, no extension across that line, and no critical scaling function there.

4. **Critical plane and isotropic bulk.** The limit \(x\to0\), the isotropic three-dimensional model, its exact critical point, and its free energy remain outside the proved theorem.

5. **Cubic sign criterion.** Corollary B.1 records that a certified \(v_3\ge3\) would imply \(I_3<0\). The inequality \(v_3\ge3\) itself is not proved. The quoted \(33.011(6)\) is a series extrapolation from the literature and must not be presented as a strict threshold.

6. **Closed form and integrability.** No formula in this manuscript is a closed-form solution of the standard three-dimensional Ising model. Nothing here proves or disproves general three-dimensional integrability.

## D. Finite computation classification

The reported programs verify finite rational inequalities, overlap multiplicities, truncated moment comparisons, and small-graph examples. Their correct status is **finite checks**. They support the proof's local arithmetic but do not establish the thermodynamic limit, the planar scaling inputs, or any universal critical exponent. The manuscript already labels the enumeration programs accordingly.

## E. Required wording safeguards

The current manuscript already includes the necessary safeguards in its abstract and claim-status table. Future revisions should preserve the following wording distinctions.

- Say “proved in the strict disordered region” for Theorem 2 and its corollaries.
- Say “proved using the cited planar theorems and lattice inequalities” rather than “solved exactly.”
- Say “conditional” for Theorem 1 and for ordered nonzero-field claims.
- Say “existence and representation of the cubic coefficient” for Proposition B, with sign and nonvanishing open.
- Call \(33.011(6)\) a literature series extrapolation, never a theorem.
- Keep the sentence that the isotropic bulk free energy, exact three-dimensional critical point, and general integrability remain open.

No mandatory manuscript edit was needed after this audit. The existing declaration is consistent with the evidence. This file is the authoritative scope record for later revisions.
