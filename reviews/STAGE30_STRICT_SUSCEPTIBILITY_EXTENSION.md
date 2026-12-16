# Strict improvement of the susceptibility criterion for the scaled stack

## Statement and checkpoint

Fix negative planar thermal parameter \(x\), use the zero-field thermodynamic free state, and write \(\mathcal X(x,\lambda)\) for the limit of the scaled susceptibility in the manuscript. This stage examines whether the pressure boundary of Theorem 2.3 also supports a finite zero-field curvature. The result is affirmative. The following proof uses correlations of the true three-dimensional stack in infinite volume. No cubic isotropic critical parameter is identified.

For some constant \(r>1\), independent of \(x<0\), the conclusions about the full pressure, its zero-field susceptibility and compact-uniform field differentiation in Theorem 2 and Corollaries 2.1–2.2 extend to \(0\le 2\lambda C_x<r\). In particular the original surface \(2\lambda C_x=1\) is in its interior. This is an existence result for a sufficient margin. The proof gives \(r\) in terms of a response within the known region, with no certified numerical separation. It also sharpens Proposition A.1 to \(0<D_x<2C_x^3\).

1. The defect \(2C_x^3-D_x\) is the integral of \(g_x(u-v)(-U_{4,x}(0,z,u,v))\), where \(U_{4,x}\) is the truncated planar four-spin function. Its nonnegativity follows from Lebowitz. If this integral vanishes, the current identity \(-U_{4,x}\le2g_x(u-v)g_x(z)\) makes \(U_{4,x}=0\) almost everywhere even where \(g_x(u-v)=0\).
2. A physical-square magnetization \(Y_{a,W}=a^{15/8}\sum_{z\in W/a}\sigma_z\) would then have fourth cumulant tending to zero and variance tending to a positive value for a suitable square. The Lee–Yang product gives \(0\le y^2{\rm Var}(Y)/2-\log\mathbb E e^{yY}\le(-\kappa_4(Y))y^4/24\). Its limiting log moment would be quadratic for every real \(y\), contradicting its pressure upper bound of order \(|y|^{16/15}\) from (22) by tiling. This proves strictness.
3. Set \(x=-1,\ C=C_{-1}\). Proposition A.1 gives \(X_1=\mathcal X(-1,\lambda_1)<C/(1-2\lambda_1 C)\) at some small fixed \(\lambda_1>0\). The positive defect multiplies \(\lambda_1^2\) and the remainder is \(o(\lambda_1^2)\). Take \(r=2C[\lambda_1+1/(2X_1)]>1\).
4. Restart the entrywise Lebowitz differential bound (16) at \(\lambda_1\). For increments \(v\) with \(2vX_1<1\), the base correlation has a uniformly finite exponential moment from (17a), its unweighted mass tends to \(X_1\), and its weighted square norm is bounded by the proof of (17b). Small positive weights preserve the strict margin. The restarted Neumann bound then gives uniform weighted \(\ell^1\) and \(\ell^2\) control all the way to \(\lambda_1+v\). The fixed-window exponential integrability required for (17b) follows for arbitrary bounded couplings by the signed tile estimates (23)–(24), even when the older Gaussian determinant estimate loses its margin. The exact mesh rescaling transfers the result to all \(x<0\).

[Manuscript](PAPER.md) · [Prior tile proof and pressure estimate](STAGE29_PRESSURE_BOUNDARY_AUDIT.md)

## The fourth-cumulant defect

Let \(U_{4,x}=S_{4,x}-\sum_{\pi} g_x(i-j)g_x(k-l)\), summing the three distinct pairings of the four marks. Write \(q_x=-U_{4,x}\). Aizenman's two-current identity at zero field implies \(0\le q_x(1,2,3,4)\le 2g_x(1-2)g_x(3-4)\) at separated marks. Indeed, in a finite ferromagnetic graph the truncated four-point function equals minus twice the product of the indicated two two-point functions times the probability that the two pairs are connected in the union of their currents. First increase free boxes at fixed mesh to pass the inequality, then scale the four separated planar marks with Park's positive-mass free branch. Diagonals in the continuum have measure zero. The identity itself holds in every dimension. [Aizenman, Theorem 5.4 and equation (5.13)](https://arxiv.org/pdf/2112.04248#page=19) · [Park, Theorem 1](https://arxiv.org/pdf/2211.13468#page=3)

By the two tree integrals in Proposition A.1, exactly
\[
 \Delta_x=2C_x^3-D_x=
 \int g_x(u-v)\,q_x(0,z,u,v)\,d^2z\,d^2u\,d^2v.
 \tag{30.1}
\]
We prove that \(\Delta_x>0\). Choose a bounded physical square \(W\) with \(v=\int_{W^2}g_x(w_1-w_2)\,dw_1dw_2>0\). Such a square exists because \(C_x>0\). Write \(k=\int_{W^4}q_x\) and \(|W|\) for the area. For \(T_a=a^{15/8}\sum_{i\in W_a}\sigma_i\) with \(W_a\) an axis-aligned square of side \(\lfloor{\rm side}(W)/a\rfloor\), one has
\[
 {\rm Var}(T_a)\longrightarrow v,\qquad -\kappa_4(T_a)\longrightarrow k.
\]
Use the pointwise scaling theorem for separated marks. The \(\sigma_i^2=1\) diagonal cells are included: the scaled absolute fourth cumulant is bounded by a constant times the sum of the three two-pair products by the finite-volume Wick bound, and each such product is dominated on rounded cells by the two disjoint integrable factors \(c_W|w_i-w_j|^{-1/4}\). The same argument gives the variance. The continuum functions are in the axial-spacing convention of the paper.

For any bounded nonnegative site weights in a finite zero-field Ising model, let \(T\) be their weighted spin sum. Its moment generating function is a symmetric Lee–Yang function. For zero weights outside a window, first use \(+\epsilon\) as the exterior fields on the right half-plane and send \(\epsilon\) to zero by Hurwitz. The normalizing value at zero is nonzero and all positive real values are positive. Newman's factorization gives \(F(y)=\exp(by^2)\prod_j(1+y^2/\alpha_j^2)\), with \(b\ge0\) and \(\sum_j\alpha_j^{-2}<\infty\). Coefficient comparison and \(0\le u-\log(1+u)\le u^2/2\) for \(u\ge0\) imply
\[
 0\le \tfrac12y^2{\rm Var}(T)-\log\mathbb E e^{yT}
       \le(-\kappa_4(T))y^4/24 .                                   \tag{30.2}
\]
The possible Gaussian factor cancels. For the local \(T_a\) take the containing free plane boxes to infinity first at fixed \(a,W_a\); all functions and all four moments here then converge by local weak convergence. [Newman, Proposition 2, equations (2.1)–(2.2)](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf#page=2) · [Fröhlich and Rodriguez, Theorem 1](https://arxiv.org/pdf/1205.6643#page=3)

For \(y>0\), tile a large square by integer translates of \(W_a\). FKG in the infinite zero-field planar state gives the expectation of the product of their field exponentials at uniform \(H=ya^{15/8}\) at least the product of the single expectations. The log moment on the entire square per site tends to \(p(K_a,0,H)-p(K_a,0,0)\): conditional on the exterior, removing crossing bonds in numerator and denominator costs at most twice their total strength, which is \(o(\text{volume})\) in the box limit at fixed \(a\). Hence \(\log\mathbb E e^{yT_a}\le a^2|W_a|P_a(x,0,y)\). Equation (22) bounds the right side by \(a^2|W_a|C y^{16/15}\) for every fixed \(y\) at sufficiently small mesh. From (30.2),
\[
 ky^4/24\ge v y^2/2-|W|C y^{16/15}.                                \tag{30.3}
\]
Choose \(y\) large enough that the right side is positive. The order is fixed window, fixed field, and then \(a\downarrow0\). Increasing \(y\) here changes no uniform-mesh assumption. By the current bound, using zero on sets where \(g_x(w_3-w_4)=0\),
\[
 k^2 \le
 \left[\int_{W^4}g_x(w_3-w_4)q_x\right]
 \left[\int_{W^4}\frac{q_x}{g_x(w_3-w_4)}\right]
 \le 2|W|^3v\,\Delta_x .                                             \tag{30.4}
\]
Translation of the first mark bounds the first bracket by \(|W|\Delta_x\), and the second by \(2|W|^2v\). The inequalities prove \(\Delta_x>0\). The stage 28 construction with two alternative GKS pairings proves \(D_x>0\) separately. Both ends of the dimensionless quadratic-coefficient interval are now open.

## Restarting the estimate in the actual stack

Fix \(x=-1,\ C=C_{-1}\). In the original interval the uniform expansion (A.1b) gives
\[
 \frac{C}{1-2\ell C}-\mathcal X(-1,\ell)
 =\Delta_{-1}\ell^2+O(\ell^3[1+\log(1/\ell)]^2).
\]
Consequently there exists \(0<\ell<(2C)^{-1}\) at which this difference is positive. Write \(X=\mathcal X(-1,\ell)\), \(L_*=\ell+(2X)^{-1}\) and \(r_\chi=2CL_*>1\).

In a finite free box with the planar coupling fixed, \(\partial_t G\le G A G\) from (16), where \(A\) counts both directions of each vertical bond. Start at \(t=\ell a^{7/4}\), with \(G_{\ell,a}\) the translation-invariant two-point function of the infinite free stack at this coupling. The finite-box initial matrix is entrywise at most this infinite one by GKS. The positive matrix comparison and enlargement of the sums used in (17) give at \(t=(\ell+b)a^{7/4}\) an upper bound by \(\sum_{n\ge0}(b a^{7/4})^nG_{\ell,a}(A G_{\ell,a})^n\). It also holds pointwise in the infinite-volume free state by box exhaustion.

For \(w(z,j)=\exp(\theta|az|_\infty+\gamma|j|)\), write \(B_a(w)=a^{7/4}\sum wG_{\ell,a}\). The old (17a) gives common positive \(\theta_0,\gamma_0\) with uniformly bounded \(B_a(w_0)\), while \(B_a(1)\to X\) by Theorem 2. For a fixed \(b\) with \(2bX<1\), choose \(w=w_0^\delta\) for \(\delta>0\) small. The inequality \(w_0^\delta-1\le\delta(w_0-1)\) for \(0\le\delta\le1\) gives \(\sup_{a<a_0} 2b e^{\delta\gamma_0}B_a(w)<1\) after decreasing \(a_0\). Shrink \(w_0\) first, if necessary, to use the old uniform \(\ell^2\) estimate \(a^{3/4}\|w_0G_{\ell,a}\|_2=O(1)\) from the zero-field part of (17b). Submultiplicativity of \(w\), the two vertical shifts, and Young's convolution inequality give for norm \(j=1,2\)
\[
 \|wG_{\ell+b,a}\|_j\le
 \frac{\|wG_{\ell,a}\|_j}{1-2b e^\gamma B_a(w)}.                    \tag{30.5}
\]
The notation in (30.5) uses \(w=\exp(\theta|az|_\infty+\gamma|j_{\rm layer}|)\). All volume limits precede the mesh limit. In particular \(a^{7/4}\|wG\|_1\) and \(a^{3/4}\|wG\|_2\) are uniformly bounded. GKS extends the same bounds downward in \(\lambda\); any compact subset of \(0\le\lambda<L_*\) can be treated by its upper endpoint or a slightly larger interior value.

## Pressure, field derivatives and the anisotropic phase boundary

The proof of (17b) uses only these two weighted norms of the **full** zero-field two-point function. The field error uses the first weighted norm after GHS, and the vertical-bond error uses the second after Lebowitz. Convergence in law of the fixed-window sources depends only on the independent reference planes: separated planar spin insertions converge by Park, the Wick bound handles coincident cells, and projection onto grid blocks approximates their shared-plane overlap by (9). The earlier Gaussian determinant required \(2p\lambda C<1\) for exponential integrability. Instead use (24) with any fixed multiplier \(p>1\). For a finite patch with \(h\) planes of side length \(L\) in physical units, Cauchy–Schwarz separates field from overlap, then even and odd interfaces. In each comparison cover the patch by whole tiles \(n=c/a+O(1)\), taking \(c\) small enough for \(4p\lambda a^{7/4}\) and \(2p|y|a^{15/8}\) in (23)–(24). The number of tiles per layer and interfaces of the patch is bounded independently of \(a\). One may enlarge the support to whole tiles by GKS for nonnegative sources in the uncoupled reference. Equivalently (29.6)–(29.7) hold for marks restricted to any subset of a tile since (23) is an upper bound on the sum over the entire tile. Conditional comparison therefore gives a uniform \(p\)-th moment for each exponential. Reflection in the field deals with either sign of \(y\). This proves fixed-window log moment convergence with no determinant condition on \(p\lambda C\).

Use (17b) and send \(L,h\to\infty\) after the mesh limit to recover the full real pressure. The finite-block quadratic tangent (18) identifies its curvature with \(\lim X_a\) by tightness from (30.5). The proof of (5a) and (5b) uses the same exponential \(\ell^1\) bounds, GHS and Lee–Yang off the zero-field axis. All these estimates are uniform on compact subsets of the enlarged interval after choosing the upper endpoint once. For \(x<0\), put \(d=|x|\) in the exact mesh identity for \(P_a\); \(2\lambda C_x<r_\chi\) is exactly \(0\le\lambda d^{-7/4}<L_*\). Compact sets in \(x<0\) have \(d\) bounded above and away from zero. The lattice susceptibility rescales by \(d^{-7/4}\), and the compact-uniform curvature and pressure convergence, even in \(y\) and jointly convex in \((\lambda,y)\) at fixed \(x\), follow on this whole enlarged domain. The old rational upper bound in (4) remains an estimate on its stated range only. At \(x=-1,\ \lambda=\ell+b,\ b\ge0\) the new unweighted estimate is \(X/(1-2bX)\).

Let \(t_c(K)=\inf\{t\ge0:m_+(K,t)>0\}\), allowing \(+\infty\) in the definition. For each \(0\le\lambda<L_*\), the finite lattice susceptibility of the infinite free stack at \(K=K_{\rm sq}-a,\ t=\lambda a^{7/4}\) is finite for all sufficiently small \(a>0\). In free zero-field boxes GHS bounds the uniform-field pressure increment by \(\chi_f H^2/2\). With plus boundary, convexity lower bounds it by \(H m_+\) in the thermodynamic limit, since each plus-box zero-field magnetization is bounded below by its infinite-volume plus value. The two pressures agree by the surface estimate. Sending \(H\downarrow0\) gives \(m_+=0\). Monotonicity in \(t\) gives \(t_c(K)\ge\lambda a^{7/4}\). Since \(a^{7/4}\chi_2(K_{\rm sq}-a)\to C\),
\[
 \liminf_{K\uparrow K_{\rm sq}}
        2\chi_2(K)\tanh t_c(K)\ \ge\ 2CL_*=r_\chi>1.                \tag{30.6}
\]
This last argument only needs \(\tanh(\lambda a^{7/4})/a^{7/4}\to\lambda\) for fixed \(\lambda\), so it does not assume a separate upper estimate for the true critical curve. For comparison, Borel et al. prove the nonasymptotic sufficient criterion \(2\chi_2(K)\tanh t<1\). Equation (30.6) is on the approach \(K\uparrow K_{\rm sq}\), and the value of \(r_\chi-1\) remains implicit. [Borel et al., Theorem 1](https://arxiv.org/pdf/2404.07079#page=4)

## Integration, independent review and recovery

Theorem 2.4 begins on line 130 of the integrated manuscript, with the anisotropic curve bound at (26) and the proof beginning on line 514. The abstract, Proposition A.1, Theorem 2.3's zero-field status and the scope discussion now use the enlarged region. The proof of Theorem 2.3 also extends real pressure and all nonzero-field derivative limits to the new outer face by applying the same secant argument to the new open domain. At \(2\lambda C_x=r_\chi\) the restarted bound need not control zero-field curvature. No numerical value for \(r_\chi-1\) has been certified. A quantitative lower bound for that separation would require explicit planar amplitudes, a certified response at a fixed small positive coupling, or explicit remainder constants. The phase location farther along the actual critical curve remains open.

The SHA-256 for the pre-edit manuscript is b83f08d47aad2e539db5ef5bf33a91fcbe40193a2c6b71e0da5501d82b16a36a. Its archived copy matches the byte content and the modification time 1795323922343417159 nanoseconds since the Unix epoch. The integrated manuscript SHA-256 is be2c051e2153bb9a3150c9cd644e67c1c49da9ed52c1f42e76e44599e26b6835. All 39 existing display labels retain their original order, and new (25)–(29) are unique. An independent project referee checked (30.1)–(30.6), the Gaussian determinant replacement, the uniform norm interpolation and the quantifiers of the critical-curve corollary. The assessment of priority and external peer review remain open. [Integrated manuscript](PAPER.md) · [Archived pre-edit manuscript](archive/20261122_before_stage30_strict_susceptibility/PAPER.md) · [Independent review](STAGE30_STRICT_SUSCEPTIBILITY_INDEPENDENT.md)

The finite exact verifier checks 256 ordered four-point inequalities on a four-edge square, three rational enclosures of (30.2), and 72 entries of the correlation matrix starting at a positive vertical coupling. Here the square has variance \(320/41\), negative fourth cumulant \(128768/1681\), and finite-square defect \(19136/1681\). These fractions test the coefficients on that graph. The phase bound follows from the preceding infinite-volume and mesh estimates. All seven current manuscript-directory verification programs passed after integration. Run the new check from the project root.

~~~sh
python3 -B work/manuscripts/equation_of_state/verify_stage30_strict_susceptibility.py
~~~

[Verifier](verify_stage30_strict_susceptibility.py) · [Replay output](STAGE30_STRICT_SUSCEPTIBILITY_REPLAY.log)
