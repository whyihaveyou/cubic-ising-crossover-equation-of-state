# A centered-field test of the zero-field susceptibility limit

21 November 2026. This audit checks the magnetic response of the infinite stack at nonzero interlayer coupling in Corollary 2.1. The main estimate uses a local field around the measured spin. It provides an independent bound for the two quotients already in the paper and also controls the ordinary differential susceptibility at an approaching nonzero field. [Corollary 2.1 and its original proof](PAPER.md) · [Earlier block-average argument](STAGE20_REFEREE_AUDIT.md)

## Statement and normalization

Take \(K_a=K_{\rm sq}+xa,\ t_a=\lambda a^{7/4},\ H=ya^{15/8}\), with one vertical edge from a site to the site above. First take the three-dimensional thermodynamic pressure \(p(K_a,t_a,H)\) along free boxes at fixed \(a\). Set \(F_a(y)=a^{-2}[p(K_a,t_a,H)-p(K_a,t_a,0)]\), so \(F_a\) and \(P_a\) have the same field derivatives. Let \(G_a(r)\) be the infinite free zero-field two-point function of the stack and \(X_a=a^{7/4}\sum_r G_a(r)\). Let \(E\) be any compact subset, in the relative topology, of
\[
 \{(x,\lambda):x<0,\quad \lambda\ge0,\quad 2\lambda C_x<1\},
 \qquad C_x=|x|^{-7/4} C_{-1}.
\]
There are \(a_0,D>0\), depending on \(E\), such that for every \((x,\lambda)\in E\), \(0<a<a_0\) and \(0<|y|\le 1/4\), each of the following three quantities lies in \([0,D\,|y|^2(1+\log(1/|y|))^3]\):
\[
 X_a-\frac{F_a'(y)}y,\qquad
 X_a-\frac{2F_a(y)}{y^2},\qquad
 X_a-F_a''(y).                                                        \tag{1}
\]
At zero, \(F_a''(0)=X_a\). In particular \(\partial_y^2P_a\to\partial_y^2\Psi\) uniformly on \(E\times[-Y,Y]\) for every \(Y<\infty\), and the limiting second derivative is jointly continuous there. The power and logarithm in (1) give an upper bound on an error. The proof supplies no optimality claim.

## Input for the spatial tail

The only near-critical input needed for (1) is the following estimate. For some \(\theta,\gamma,M>0\), uniformly over \(E\) and \(0<a<a_0\),
\[
 a^{7/4}\sum_{r=(z,j)}e^{\theta |az|_\infty+\gamma |j|}G_a(r)\le M.    \tag{2}
\]
To check the margin, at a fixed \((x,\lambda)\) the tilted single-plane mass \(U_a(\theta)=a^{7/4}\sum_z e^{\theta|az|_\infty}G_{2,a}(z)\) converges for small \(\theta\) to \(U_x(\theta)\), with \(U_x(0)=C_x\). The subcritical FK bound (8.6) has the factor \(\pi_1(|z|\wedge L)^2 e^{-c|z|/L}\). At \(q=2\), \(L\asymp |p-p_c|^{-1}\asymp_x a^{-1}\), and the critical one-arm probability is at most \(C r^{-1/8}\). Together with the positive-mass full-plane two-point scaling theorem, these bounds give the claimed convergence by dominated convergence. [Duminil-Copin and Manolescu, Theorem 1.13 and (8.6)](https://doi.org/10.1017/fmp.2022.16) · [Duminil-Copin, Hongler and Nolin, Lemma 5.4](https://www.ihes.fr/~duminil/publi/RussoSeymourWelsh.pdf#page=25) · [Chelkak, Izyurov and Mahfouf, Theorem 1.1](https://arxiv.org/pdf/2104.12858#page=4) · [Axial-mesh identification](PLANAR_DUAL_IDENTIFICATION_20261121.md)

The zero-field Lebowitz inequality on each finite free graph bounds the coupling derivative of the two-point matrix by \(G A G\) entrywise, with \(A\) the vertical adjacency. Iteration gives the convolution series in (17) of the paper. Its weighted mass is at most \(U_a(\theta)/(1-2\lambda e^\gamma U_a(\theta))\). Choose positive \(\theta,\gamma\) small enough for the denominator to have a mesh-independent margin. Cover \(E\) by finitely many relative rectangles whose largest \(x,\lambda\) lie inside the strict domain. GKS bounds each two-point function by its value at that corner at the same mesh. The smallest weights and largest bounds of this finite cover give (2). [Lebowitz, section 2, remarks (i)](https://www-fourier.ujf-grenoble.fr/~coquilll/files/Lebowitz_GHS74.pdf#page=5) · [Endpoint-preserving derivation in (16)–(17a)](PAPER.md)

## A field around the measured spin

Write \(\chi=\sum_rG_a(r)\), and take a finite set \(B\) containing the origin. For \(H>0\), set \(S_B=\sum_{v\in B}\sigma_v\). Field monotonicity, expansion of the numerator at zero field and a separate GHS estimate of the denominator give
\[
 \frac{m(H)}{H}\ \ge\
 \frac{\langle \sigma_0 e^{H S_B}\rangle_0^f}
      {H\langle e^{H S_B}\rangle_0^f}
 \ \ge\ \Big(\sum_{v\in B}G_a(v)\Big)e^{-H^2 |B|\chi/2},
 \qquad m(H)=\partial_H p(K_a,t_a,H).                               \tag{3}
\]
The subscript 0 in the ratio denotes the full stack at zero magnetic field with all vertical bonds present. In a finite free box the field derivative of a magnetization is a nonnegative covariance. The exponential numerator has zero even-order coefficients by spin flip. Its linear coefficient is the sum of origin-to-\(B\) correlations. Every higher odd-order coefficient is nonnegative by GKS applied to each spin monomial, including repeated marks. For \(l(u)=\log\langle e^{u S_B}\rangle_0\), \(l(0)=l'(0)=0\). Nonuniform-field GHS gives \(l''(u)\le l''(0)\le |B|\chi\) for all \(u\ge0\), including when the field vanishes outside \(B\). Integration proves the second inequality first on finite free graphs, and then for the spin-flip-symmetric free limit. [Lebowitz, (1.4)–(1.8) and proof in section 2](https://www-fourier.ujf-grenoble.fr/~coquilll/files/Lebowitz_GHS74.pdf) · [Camia, Garban and Newman, precise finite-graph GHS in Theorem 1.5](https://arxiv.org/pdf/1205.6612#page=3)

For the first inequality of (3), fix a free cube \(D\supset B\) around zero. In a much larger free cube \(\Lambda\), each site \(u\) with \(u+D\subset\Lambda\) has uniform-field magnetization at least the central magnetization of \(D\) with field \(H{\bf1}_B\). To see this, start from the isolated translate of \(D\) and add the missing nonnegative bonds and fields using GKS. Boundary sites have nonnegative magnetization. Average over \(\Lambda\), take \(\Lambda\uparrow\mathbb Z^3\), then \(D\uparrow\mathbb Z^3\), keeping \(a,H,B\) fixed. The finite-volume averaged magnetization tends to the uniform-pressure derivative at \(H>0\) by convex convergence and differentiability. The finite support of the tilt gives convergence of each term of its ratio. The fixed-mesh differentiability also follows from GHS alone here: the finite-volume scaled second derivative is between 0 and \(X_a\) at every real \(y\), so both \(F_a\) and \(X_a y^2/2-F_a\) are convex after the volume limit. This makes \(F_a'\) Lipschitz, gives \(F_a'(0)=0\) by symmetry, and gives \(0\le F_a'(y)/y\le X_a\) when \(y\ne0\).

Choose \(B=\{(z,j): |az|_\infty\le R,\ |j|\le R\}\) with \(R\ge1,\ a\le1\). Put \(\kappa=\min(\theta,\gamma)\). Its missing scaled two-point mass is at most \(M e^{-\kappa R}\) by (2), and \(a^2|B|\le 27R^3\). Since \(a^{7/4}m(H)/H=F_a'(y)/y\) and \(H^2|B|\chi=y^2a^2|B|X_a\), (3) and \(1-e^{-u}\le u\) imply
\[
 0\le X_a-\frac{F_a'(y)}y
       \le M e^{-\kappa R}+\frac{27}{2}M^2 y^2 R^3.                 \tag{4}
\]
Take \(R=\max(1,2\kappa^{-1}\log(1/|y|))\). The tail is at most \(M y^2\), including when the maximum is 1. The same choice bounds \(X_a-F_a'(v)/v\) simultaneously for \(0<|v|\le |y|\). Integration in \(v\) gives the second bound of (1). Reflection gives negative fields. This derivation does not require convergence of the three-variable pressure for its finite-mesh inequalities.

## Actual differential susceptibility

Positive-field GHS makes \(F'_a\) concave on the positive half-axis. This follows from finite-volume GHS and convergence of the first derivatives at fixed mesh by convexity. The Lee–Yang circle theorem gives analyticity on the open positive half-axis, with the negative half-axis covered by spin flip. Thus \(F''_a(y)\) exists there and for \(y>0\)
\[
 \frac{F'_a(2y)-F'_a(y)}{y}\le F_a''(y)\le X_a,\qquad
 0\le X_a-F_a''(y)\le 2\left[X_a-\frac{F'_a(2y)}{2y}\right].       \tag{5}
\]
Use (4) at \(2y\) to obtain (1). Sending \(y\to0\) in the first bound of (1) identifies the ordinary derivative \(F_a''(0)\). [Lee and Yang, circle theorem](https://doi.org/10.1103/PhysRev.87.410) · [Fröhlich and Rodriguez, Proposition 7 and the free-boundary extension in section 4](https://arxiv.org/pdf/1205.6643#page=12)

In lattice terms \(F_a''(y)=a^{7/4}\sum_r\langle\sigma_0;\sigma_r\rangle^f_H\), where the semicolon denotes covariance. For a finite free box the scaled variance of the total spin per site gives the second field derivative. FKG and GHS bound each covariance between 0 and \(G_a(r)\) at every nonnegative uniform field, and spin flip gives the same at negative field. For fixed displacement the volume-averaged covariance tends to its infinite free value: the separate one- and two-spin expectations in the interior are squeezed by increasing finite centered boxes and the infinite free state using GKS, and the boundary fraction tends to zero. The summable \(G_a\) dominates the displacement sum. Away from zero the finite-volume pressure second derivatives converge by the Lee–Yang argument below. At zero the same sum equals \(X_a\) by definition, and (4) identifies it with the ordinary curvature. This proves the connected correlation interpretation at every real field involved in (1).

## Uniform convergence of the differential response

For clarity, the real pressure input here is the pointwise, full-sequence convergence furnished by (17b) for every fixed real \(y\). Compact-uniform real convergence can be verified without any magnetic derivative limit. On the \(x=-1\) slice, use \(P_a(-1,0,0)=0\), GKS monotonicity in \(\lambda,|y|\), and convex secants to a larger corner remaining in \(2\lambda C_{-1}<1\). Its bounded pressure controls the Lipschitz constants on the smaller rectangle including \(\lambda=0\). Finite nets give uniform convergence on that rectangle. For variable \(x<0\) put \(d=|x|\). The exact equality \(P_a(x,\lambda,y)=d^2P_{da}(-1,\lambda d^{-7/4},yd^{-15/8})\) and the positive lower and finite upper bounds on \(d\) on \(E\) complete this real-pressure step. The same argument gives joint continuity of the real limit. [Fixed-patch pressure proof](DISORDERED_PATCH_PRESSURE_20261121.md)

At fixed \(0<\delta\le1/4\), \(2F_a(\delta)/\delta^2\) therefore converges uniformly on \(E\). By (1) its uniform distance to \(X_a\) goes to zero with \(\delta\), uniformly in all small meshes. Comparing two arbitrary meshes at this same field proves that \(X_a\) is uniformly Cauchy on \(E\). Denote its continuous limit by \(\mathcal X\). On each bounded real field interval \(F_a'\) have a common Lipschitz bound \(M\). A secant over a fixed increment \(s\) differs from \(F'_a\) by at most \(M|s|/2\), which gives joint compact-uniform first-derivative convergence. Formula (4) then identifies \(\partial_y^2\Psi(x,\lambda,0)=\mathcal X(x,\lambda)\) and permits \(a\) and \(y\) to tend to zero at arbitrary relative speeds, including with converging \((x,\lambda)\) in \(E\).

For \(\delta\le |y|\le Y\), \(0<\delta<Y<\infty\), there is a mesh- and parameter-uniform bound on the third field derivative on a slightly enlarged compact interval away from zero. Indeed, on each right half-plane disc centered on the positive real axis, of radius smaller than its center, let \(F_{a,\Lambda}(z)\) be the normalized free finite-volume field increment with the log branch real on the positive axis. Its real part is bounded above by \(F_{a,\Lambda}(\operatorname{Re}z)\le M(\operatorname{Re}z)^2/2\) by the partition-function triangle inequality and GHS. The center value is nonnegative and has the same bound. Borel–Carathéodory on smaller discs bounds the entire logarithm there. Lee–Yang excludes zeros throughout each disc. For fixed \(a\), normal families and the real thermodynamic pressure give the holomorphic thermodynamic limit, with convergence of the finite-volume derivatives by Cauchy's formula. A finite cover by smaller discs, Cauchy's estimate and reflection now give the asserted third-derivative bound also for the thermodynamic \(F_a\). A centered second difference of step \(s\) differs from \(F_a''(y)\) by \(O_{\delta,Y,E}(|s|)\). Real compact-uniform pressure convergence makes these second differences uniformly Cauchy at fixed \(s\), then sending \(s\to0\) identifies their limit with \(\partial_y^2\Psi\) by integration twice, or by holomorphy at fixed parameters. This proves uniform curvature convergence away from zero. On \(|y|<\delta\) use (1), uniform convergence of \(X_a\) and then \(\delta\downarrow0\) to obtain the same conclusion through zero. These arguments require no common zero-free complex disc centered at zero.

## Finite check and remaining range

As a check on the signs, enumerate the 256 configurations of a free \(2\times2\times2\) box with \(e^{2K}=3/2,\ e^{2t}=4/3,\ e^{2H}=9/8\). Take the origin on the lower layer and \(B\) that layer. By vertex transitivity \(\chi=\langle\sigma_0 S\rangle_0=53998272/29514193\), with \(S\) the total spin. The anchored sum is \(Q_B=\langle\sigma_0S_B\rangle_0=44579268/29514193\). Weights proportional to \((3/2)^{n_{\rm horiz,=}}(4/3)^{n_{\rm vert,=}}\) are rational. A field on \(A\) multiplies them by \((9/8)^{n_{+,A}}\). This gives \(m_{B}(H)\simeq0.0886567163,\ m(H)\simeq0.1071517858,\ \operatorname{Var}_H(S)/8\simeq1.7994645204\). To check the logarithm rigorously put \(r=1/17,\ h_-=\sum_{k=0}^5 r^{2k+1}/(2k+1)\), \(h_+=h_-+r^{13}/[13(1-r^2)]\). Then \(h_-\le H\le h_+\). With \(v=h_-^2|B|\chi/2\), direct rational comparison gives \(m(H)\ge m_B(H)\ge h_+Q_B/(1+v+v^2/2)\), whose last term bounds \(H Q_B e^{-H^2|B|\chi/2}\) from above. Likewise \([m(2H)-m(H)]/h_-\simeq1.7609265704\) is below \(\operatorname{Var}_H(S)/8\). The proof of (1) is independent of this example.

For \(x=0\), for ordered planes \(x>0\), and when \(2\lambda C_x\ge1\), this proof has no compact-uniform zero-field spatial estimate (2). Beyond the pointwise theorem's strict domain it also requires a full-sequence real-pressure input. The domain boundary, any complex disk of field analyticity about zero in scaled units, optimal error rates, and the isotropic three-dimensional critical point remain undetermined by this argument.

