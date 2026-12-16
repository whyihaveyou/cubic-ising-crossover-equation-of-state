# Magnetic response of weakly coupled near-critical Ising planes

*Research manuscript · revised 22 November 2026*

## Abstract

We study the nearest-neighbour Ising ferromagnet on a stack of square planes with planar coupling \(K_{\rm sq}+xa\), vertical coupling \(\lambda a^{7/4}\) and uniform field \(ya^{15/8}\). Each pressure is taken in the three-dimensional thermodynamic limit. Write \(C_x\) for the integrated disordered planar spin two-point function. For some \(r_\chi>1\), the excess pressure over uncoupled zero-field planes, divided by \(a^2\), converges locally uniformly for \(x<0,\ 0\le2\lambda C_x\le r_\chi\) and real \(y\). In the open region \(2\lambda C_x<r_\chi\), the first two field derivatives converge through zero field and the limiting curvature equals the scaled susceptibility. In particular this holds on the earlier sufficient surface \(2\lambda C_x=1\). The pressure is homogeneous under thermal rescaling, jointly convex in \((\lambda,y)\) at fixed \(x\), and analytic in the field on either open half-plane at fixed real \(x,\lambda\). Joint convexity including \(x\) fails on the decoupling plane. The quadratic interplane correction to the scaled susceptibility lies strictly between \(2C_x^3\) and \(4C_x^3\). Its upper gap follows from a planar fourth-cumulant integral. Starting a correlation comparison at a small positive interplane coupling transfers that gap to the enlarged disordered region and gives \(\liminf_{K\uparrow K_{\rm sq}}2\chi_2(K)\tanh t_c(K)>1\) for the vertical ordering threshold. At zero field on the ordered square-lattice thermal path, we identify the cubic interplane pressure coefficient with a uniform error. The extension to the full three-variable range remains conditional.

## Claim-status declaration

Theorem 2 identifies the zero-field susceptibility in a sufficient disordered region. Theorem 2.3 extends the pressure and the nonzero-field response to its boundary. Theorem 2.4 proves finite zero-field curvature on and strictly past that surface. Propositions A and A.1 give its first and second susceptibility responses to the interplane coupling at decoupling. The supplement proves Proposition B along the ordered square-lattice thermal path at zero field. Conditional Theorem 1 states the proposed extension to the full parameter range. [Disordered pressure proof](DISORDERED_PATCH_PRESSURE_20261121.md) · [Independent reconstruction](STAGE19_DISORDERED_WINDOW_INDEPENDENT_REVIEW.md) · [Independent finite-window review](STAGE19_LOCAL_WINDOW_MOMENT_REVIEW.md) · [General-parameter review](INDEPENDENT_AUDIT_20261121.md) · [Joint-response proof](JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md) · [Referee audit of parameter and derivative limits](STAGE20_REFEREE_AUDIT.md) · [Curvature and centered-field proof](STAGE21_LIMIT_AUDIT.md)

| Component | Status | Scope |
| --- | --- | --- |
| Thermodynamic pressure at fixed mesh, same-temperature subtraction, joint convexity in \((\lambda,y)\) at fixed \(x\), and field symmetry | Proved | The finite-range thermodynamic limit transfers the finite-volume inequalities |
| Planar two-point scaling, correlation length and tails, disordered full-plane multipoint branch | External theorems | Section 2 fixes the mesh, mass signs, spin graph and boundary convention |
| Proposition A, joint disordered-side magnetic response | Proved from planar theorems and lattice inequalities | Uniform \(O_x(\lambda^2)\) remainder for the full lattice and exponential endpoint tightness in the strict sufficient region |
| Proposition A.1, quadratic susceptibility response | Proved for each fixed \(x<0\) at zero field | Uniform lattice remainder in (A.1b), joint limit in (A.1c) and continuum integral in (A.1a) |
| Theorem 2, disordered-region pressure and curvature | Proved from planar theorems and lattice inequalities | For every fixed \(x<0,\ \lambda\ge0,\ 2\lambda C_x<1\) and real \(y\), the full pressure sequence converges. Its zero-field curvature identifies the scaled lattice susceptibility |
| Corollary 2.2, differential magnetic susceptibility | Proved in the same disordered region | Compact-uniform convergence of the second field derivative through zero, with the error in (5b) uniform at small mesh |
| Theorem 2.3, pressure through the boundary \(2\lambda C_x=1\) | Proved for \(x<0\) | Compact-uniform pressure and weighted homogeneity on the closed strip, joint convexity in \((\lambda,y)\) at fixed \(x\), holomorphy in the field on each open half-plane |
| Theorem 2.4, improved susceptibility criterion | Proved for \(x<0\) | A mesh-independent \(r_\chi>1\) gives compact-uniform pressure curvature for \(2\lambda C_x<r_\chi\) and a lower bound for the anisotropic critical curve as \(K\uparrow K_{\rm sq}\) |
| Proposition B and Corollary B.1, cubic interplane response and bounds in terms of the planar susceptibility ratio | Proved at zero field | Equal planar couplings \(K_{\rm sq}+xa\), \(x>0\). A certified \(v_3\ge3\) would imply \(I_3<0\). The sign and nonvanishing remain open |
| Conditional Theorem 1, the full three-variable pressure | Conditional | Source domination, the horizontal boundary comparison, uniform area and height errors, and the thermal continuity comparison remain to be checked |
| Enumeration programs | Finite checks | Nine programs check the main sections, including the fourth-cumulant and correlation estimates for the enlarged region. Two further programs check the cubic identities in the supplement |

The scaling path describes dimensional crossover at decoupled critical planes. The isotropic bulk free energy, the exact three-dimensional critical point and general integrability remain open in this work.

## Note added (16 December 2026)

Independent work of Y. Shmalo (*The cubic Ising pressure: determinants, weakly coupled planes and a certified expansion*, Zenodo, DOI 10.5281/zenodo.25201154, deposited 14 December 2026) proves the 8/7 excess-pressure law for square critical planes with a weak vertical coupling, complementing Theorem 1 of the companion crossover manuscript cited herein.

## 1. Model and results

Write a site as \(v=(z,j)\in\mathbb Z^2\times\mathbb Z\). In a finite box \(\Lambda\), the weight of a spin configuration is
\[
 \exp\!\left(K\sum_{\langle v,w\rangle_{\rm pl}}\sigma_v\sigma_w
       +t\sum_{\langle v,w\rangle_z}\sigma_v\sigma_w
       +H\sum_{v\in\Lambda}\sigma_v\right).
\]
Each undirected bond is counted once. The dimensionless pressure \(p(K,t,H)\) is the limit of \(|\Lambda|^{-1}\log Z_\Lambda\) along rectangular boxes with all sides tending to infinity. Cutting bonds of total strength \(b\) changes the logarithm by at most \(b\), giving existence by tiling and agreement of the free and periodic limits. Put \(p_2(K,0)=p(K,0,0)\), and let \(K_{\rm sq}=\frac12\log(1+\sqrt2)\). Throughout, \(a\) is the physical **axial** spacing of the square lattice in the plane. The layer index remains discrete. For fixed \(x,y\in\mathbb R,\ \lambda\ge0\), put
\[
 K_a=K_{\rm sq}+xa,\qquad t_a=\lambda a^{7/4},\qquad
 H_a=ya^{15/8},\qquad
 P_a(x,\lambda,y)=a^{-2}\big[p(K_a,t_a,H_a)-p_2(K_a,0)\big].
 \tag{1}
\]
Only sufficiently small \(a>0\) enter, so \(K_a>0\). The planar pressure at the **same temperature** in (1) removes the whole uncoupled zero-field background, including its singular temperature dependence.

**Conditional Theorem 1 (pressure and field).** Assume the uniform horizontal-boundary estimate in Lemma 5, the area and height limit exchanges in (13)--(15), and the source-moment domination in Lemmas 3--4. For joint continuity also assume the uniform thermal comparison of Section 5. Then \(P_a\) has a finite full-sequence limit \(\Psi(x,\lambda,y)\). This function is jointly continuous. At fixed \(x\) it is jointly convex on \([0,\infty)\times\mathbb R\) in \((\lambda,y)\) and even in \(y\). For \(d>0\),
\[
 \Psi(x,\lambda,y)=d^2\Psi(x/d,\lambda/d^{7/4},y/d^{15/8}).
 \tag{2}
\]
At every \(y\ne0\), the field derivatives of each fixed order converge locally uniformly on its real half-axis. In particular, for the lattice magnetization \(m=\partial_H p\),
\[
 \lim_{a\downarrow0}a^{-1/8}m(K_a,t_a,ya^{15/8})
       =\partial_y\Psi(x,\lambda,y).
 \tag{3}
\]
The right side of (3) is the magnetic equation of state in this crossover limit. Its pressure at \(y=0\) equals the weak-coupling zero-field excess, and \(\Psi(x,0,0)=0\).

For \(x<0\), write \(G_{2,a}(z)=\langle\sigma_0\sigma_z\rangle_{K_a}\), \(g_x(u)=\lim_{a\downarrow0}a^{-1/4}G_{2,a}([u/a])\) for \(u\ne0\), and \(C_x=\int_{\mathbb R^2} g_x(u)\,du\). Thus \(0<C_x=|x|^{-7/4}C_{-1}<\infty\). Write \(\chi_3(K,t)=\sum_{z,j}\langle\sigma_{0,0}\sigma_{z,j}\rangle_{K,t}^{f}\), with the free zero-field state and field normalization in (1).

**Proposition A (uniform lattice susceptibility near decoupling).** Fix \(x<0\). Define \(C_a=a^{7/4}\chi_2(K_a)\) and \(X_a(\lambda)=a^{7/4}\chi_3(K_a,\lambda a^{7/4})\). There exist \(a_x,\lambda_x,d_x>0\) such that for every \(0<a<a_x\) and \(0\le\lambda<\lambda_x\),
\[
 |X_a(\lambda)-C_a-2\lambda C_a^2|\le d_x\lambda^2,\qquad
 \lim_{\substack{a\downarrow0\\\lambda\downarrow0}}
 \frac{X_a(\lambda)-C_a}{\lambda}=2C_x^2.                         \tag{A}
\]
For every fixed \(0\le2\lambda C_x<1\), the scaled two-point mass of the full stack has uniformly bounded exponential moments in \((az,j)\), as in (17a). The proposition holds independently of Conditional Theorem 1.

**Proposition A.1 (quadratic susceptibility response at decoupling).** Fix \(x<0\), set \(s=a^{7/4}\), and use the zero-field infinite-volume free state at \(K_a=K_{\rm sq}+xa,\ t=\lambda s\). Let \(S_{4,a}(0,z,u,v)\) be the raw four-spin expectation in one uncoupled plane. Write \(S_{4,x}\) for its continuum limit with factor \(a^{-1/2}\) at distinct physical points, in the axial normalization of \(g_x\). Define
\[
 D_x=\int_{(\mathbb R^2)^3}g_x(u-v)
 \big[S_{4,x}(0,z,u,v)-g_x(z)g_x(u-v)\big]\,d^2z\,d^2u\,d^2v .
 \tag{A.1a}
\]
Define \(D_a\) by the analogous lattice sum over all \(z,u,v\in\mathbb Z^2\), with \(s^3\) multiplying the sum and \(G_{2,a},S_{4,a}\) in place of \(g_x,S_{4,x}\). The integral converges absolutely, \(D_a\to D_x\), and \(0<D_x<2C_x^3\). The strict upper endpoint is proved with Theorem 2.4. Put \(L_\lambda=1+\log(1/\lambda)\). For all sufficiently small \(a,\lambda>0\), with a remainder constant depending only on \(x\),
\[
 X_a(\lambda)=C_a+2\lambda C_a^2+\lambda^2(2C_a^3+D_a)
                  +O_x(\lambda^3L_\lambda^2).
 \tag{A.1b}
\]
For any relative rate at which the two parameters tend to zero,
\[
 \lim_{\substack{a\downarrow0\\ \lambda\downarrow0}}
 \frac{X_a(\lambda)-C_a-2\lambda C_a^2}{\lambda^2}=2C_x^3+D_x .
 \tag{A.1c}
\]
In particular, Theorem 2 gives the right-hand expansion of the physical zero-field curvature \(\mathcal X(x,\lambda)\) by first taking \(a\downarrow0\) in (A.1b) at fixed small \(\lambda>0\). Its quadratic coefficient lies in \((2C_x^3,4C_x^3)\).

**Theorem 2 (disordered-region pressure and susceptibility).** Fix \(x<0\) and \(\lambda\ge0\) with \(2\lambda C_x<1\). For every fixed \(y\in\mathbb R\) the excess pressure in (1) has a finite full-sequence limit \(\Psi(x,\lambda,y)\). At fixed \(x\) this function is jointly convex on \([0,(2C_x)^{-1})\times\mathbb R\) and even in \(y\). Its zero-field curvature satisfies
\[
 C_x\le \mathcal X(x,\lambda)
    :=\lim_{a\downarrow0}X_a(\lambda)=\partial_y^2\Psi(x,\lambda,0)
    \le \frac{C_x}{1-2\lambda C_x}.                                \tag{4}
\]
At each fixed \(x<0\), Proposition A further gives
\[
 \mathcal X(x,\lambda)=C_x+2\lambda C_x^2+O_x(\lambda^2)
       \qquad(\lambda\downarrow0).                                  \tag{5}
\]
Applying (4) to (A.1b) refines (5) to \(\mathcal X(x,\lambda)=C_x+2\lambda C_x^2+\lambda^2(2C_x^3+D_x)+O_x(\lambda^3L_\lambda^2)\). The theorem uses the finite-patch comparison (17b) and the published planar inputs. The inequality \(2\lambda C_x<1\) is sufficient for this construction. It gives no equality locating the phase boundary.

**Corollary 2.1 (joint parameter convergence and the zero-field limit).** On every compact subset of
\[
 \mathcal U=\{(x,\lambda,y):x<0,\ \lambda\ge0,\ 2\lambda C_x<1,\ y\in\mathbb R\}
\]
in its relative topology, \(P_a\to\Psi\) and \(\partial_yP_a\to\partial_y\Psi\) uniformly. Here \(\partial_yP_a=a^{-1/8}\partial_Hp\). The limit \(\Psi\) is jointly locally Lipschitz in all three variables in this region. Put \(F_a(y)=P_a(x,\lambda,y)-P_a(x,\lambda,0)\). On any allowed compact set of \((x,\lambda)\), there are \(D,a_0>0\) such that for every \(0<a<a_0\) and \(0<|y|\le1/2\),
\[
 0\le X_a(\lambda)-2F_a(y)/y^2\le D|y|^{1/2},\qquad
 0\le X_a(\lambda)-F_a'(y)/y\le D|y|^{1/2}.                       \tag{5a}
\]
Consequently both quotients tend to \(\mathcal X(x,\lambda)\) as \(a\downarrow0\) and \(y\to0\) jointly at fixed \(x,\lambda\). The convergence of \(X_a\) to \(\mathcal X\) is uniform on allowed compact sets of \((x,\lambda)\).

**Corollary 2.2 (differential susceptibility through zero field).** Let \(E\) be any compact subset of \(\{(x,\lambda):x<0,\ \lambda\ge0,\ 2\lambda C_x<1\}\). For each \(Y<\infty\), \(Y\ge0\), the scaled differential susceptibility \(\partial_y^2 P_a=a^{7/4}\partial_H^2 p(K_a,t_a,ya^{15/8})\) converges uniformly on \(E\times[-Y,Y]\) to the jointly continuous function \(\partial_y^2\Psi\). There are \(a_E,D_E>0\) such that for every \((x,\lambda)\in E\), \(0<a<a_E\) and \(0<|y|\le1/4\),
\[
 0\le X_a-Q\le D_E |y|^2(1+\log(1/|y|))^3,\qquad
 Q\in\left\{\frac{F_a'(y)}{y},\ \frac{2F_a(y)}{y^2},\ F_a''(y)\right\}.   \tag{5b}
\]
At \(y=0\), \(F_a''(0)=X_a\).

**Theorem 2.3 (pressure through the boundary of the susceptibility criterion).** Let \(\lambda_b(x)=(2C_x)^{-1}\) for \(x<0\) and let
\[
 \mathcal D=\{(x,\lambda,y):x<0,\ 0\le\lambda\le\lambda_b(x),\ y\in\mathbb R\}.
\]
The real pressures \(P_a\) converge locally uniformly on \(\mathcal D\) to a jointly locally Lipschitz function \(\Psi\) satisfying (2). For each fixed \(x<0\), \(\Psi\) is even in \(y\) and jointly convex on \([0,\lambda_b(x)]\times\mathbb R\) in \((\lambda,y)\). For each fixed pair \((x,\lambda)\) in this domain, its field dependence extends holomorphically to each open half-plane \(\operatorname{Re}y>0\) and \(\operatorname{Re}y<0\) from the corresponding real half-axis. Every fixed-order field derivative converges locally uniformly on \(\mathcal D\cap\{y\ne0\}\).

More generally, along any sequence \(a_n\downarrow0\), \((x_n,\lambda_n,y_n)\to(x,\lambda,y)\in\mathcal D\) with \(\lambda_n\ge0\), the lattice pressures converge to this limit. Approaches to \(\lambda_b(x)\) may have \(\lambda_n>\lambda_b(x_n)\). For \(y\ne0\) the same statement holds for the field derivatives. At \(2\lambda C_x=1,\ y=0\) the value of the pressure follows by continuity from the strict region. Theorem 2.4 identifies the finite zero-field susceptibility there.

At \(\lambda=0\) the limiting pressure fails to be jointly convex in \((x,y)\). In particular the three-variable pressure violates the convexity inequality on a compact line segment in the domain. The proof below gives a strict midpoint violation inside \(2\lambda C_x<1\).

**Theorem 2.4 (strict improvement of the susceptibility criterion).** There is an \(r_\chi>1\), independent of \(x<0\), such that on \(0\le2\lambda C_x<r_\chi,\ y\in\mathbb R\), the pressure and its first two field derivatives converge locally uniformly in the three real parameters. Its zero-field curvature is finite and equals \(\mathcal X(x,\lambda)=\lim_{a\downarrow0}a^{7/4}\chi_3(K_a,\lambda a^{7/4})\). The direct and differential field estimates (5a)–(5b) hold on compact subsets of this enlarged region. The pressure and the nonzero-field conclusions of Theorem 2.3 extend to \(2\lambda C_x=r_\chi\).

One choice of \(r_\chi\) uses a point strictly inside the original region. Write \(C=C_{-1}\) and choose a sufficiently small fixed \(\ell>0\), set \(X=\mathcal X(-1,\ell)\), and put
\[
 L_*=\ell+(2X)^{-1},\qquad r_\chi=2C L_*>1.
 \tag{25}
\]
At \(x=-1\) and \(\ell\le\lambda<L_*\), the upper bound for the limiting susceptibility is \(X/[1-2(\lambda-\ell)X]\). For \(0\le K<K_{\rm sq}\) let \(t_c(K)=\inf\{t\ge0:m_+(K,t)>0\}\) be the vertical coupling threshold at fixed horizontal coupling \(K\). Then
\[
 \liminf_{K\uparrow K_{\rm sq}}2\chi_2(K)\tanh t_c(K)\ \ge\ r_\chi>1.
 \tag{26}
\]
The separation from 1 in (25) is implicit. The inequality describes the anisotropic approach to decoupled critical planes.

Proposition B in the supplement gives the separate zero-field pressure expansion for ordered square layers and small scaled interplane coupling.

Harbus, Hankey, Stanley and Chang proposed a homogeneous Gibbs potential for these Ising planes, including both uniform and staggered fields. Setting the staggered field to zero and using the area rescaling \(d^2\) converts their respective temperature, interplane and uniform-field powers \(1/2,7/8,15/16\) into the weights \(1,7/4,15/8\) in (2). Citteur and Kasteleyn studied the critical behaviour of the second and third susceptibility derivatives in \(\tanh(t)\) at decoupling. Liu and Stanley derived identities for the first few anisotropy derivatives at decoupling. Proposition A.1 controls the remainder along simultaneous thermal and interplane limits and expresses the returning contribution as a massive planar integral. Borel and co-authors proved the sufficient lattice criterion \(2\chi_2(K)\tanh t<1\) for this stack. Equation (26) gives a strictly larger asymptotic lower bound as \(K\uparrow K_{\rm sq}\). The spatial moment estimate in Section 6 supplies the tightness used in (4). [Harbus et al. (1973)](https://doi.org/10.1103/PhysRevB.8.2273) · [Citteur and Kasteleyn (1972)](https://doi.org/10.1016/0375-9601%2872%2990745-1) · [Liu and Stanley (1973)](https://doi.org/10.1103/PhysRevB.8.2279) · [Borel et al., Theorem 1](https://arxiv.org/pdf/2404.07079#page=4)

Basaiawmoit and Singh developed approximants for the susceptibility crossover function of quasi-two-dimensional Ising systems using high-temperature series and Padé approximation. The finite-patch estimates below address the thermodynamic existence and local uniformity questions. Enting also published upper bounds for anisotropic models and a subsequent correction. [Basaiawmoit and Singh (1983)](https://doi.org/10.1088/0022-3719/16/2/020) · [Enting (1973)](https://doi.org/10.1016/0375-9601%2873%2990630-0) · [Enting's correction](https://doi.org/10.1016/0375-9601%2873%2990828-1)

For a single critical plane Camia, Garban and Newman constructed a continuum spin field in a vanishing magnetic field. In a bounded critical double layer with plus boundary, Junnila, Saksman and Webb constructed the product spin field and its perturbation by a compactly supported source. In (1) both individual spins and neighbouring-layer products receive sources. The interfaces share intermediate layers, and the temperature, the horizontal observation area and the height all enter the estimates. [Camia, Garban and Newman, *Planar Ising magnetization field II*](https://arxiv.org/abs/1307.3926) · [Junnila, Saksman and Webb, Theorems 1.5 and 1.6](https://arxiv.org/pdf/1806.02118#page=6)

## 2. Planar input and a local moment estimate

Sections 2–5 develop the conditional pressure construction. Lemmas 3–5 record the proposed estimates and their arguments. The boundary, source and temperature uniformity requirements are listed in the opening declaration and the independent review. Section 6 proves Theorems 2, 2.3 and 2.4 and Propositions A and A.1 on their stated domains.

Use independent full-plane, spin-flip symmetric Ising layers at \(K_a\). For \(x>0\), choose the plus or minus infinite-volume pure state with equal probability, independently for each layer. For \(x\le0\), use the unique zero-field state. For separated planar points the mass-\(m\) square-lattice scaling functions apply with rhombus side \(\delta=a/\sqrt2\) and \(m=-2x\) on the physical white lattice. Indeed \(\tan\widehat\theta=2e^{-2K}/(1-e^{-4K})=1/\sinh(2K)\). With the elliptic nome \(q\), \(\tan\widehat\theta=1+4q+O(q^2)\), so \(q=-x\delta+O_x(\delta^2)\). For \(x\ne0\) replacing \(\delta\) by \(2q/(-2x)\) rescales coordinates by \(1+O_x(a)\) and realizes the exact fixed-mass parametrization with the same spin weights. Park's Theorem 1 gives the ordered plus branch on faces of \(\Lambda\) at negative mass and the disordered free branch on faces of \(\Lambda^*\) at the opposite positive mass, for separated marks of order \(n\ge2\). For \(x<0\) choose \(\Lambda^*\) so that its face centres coincide with the physical spin grid, up to translating the entire square lattice. On that free branch a disagreeing bond carries relative weight \(\tan(\widehat\theta/2)=e^{-2K_a}\). The free boundaries on corresponding finite sets and all spin monomials therefore agree termwise. The equality uses a relabelling of two copies of the same spin model. Kramers–Wannier duality fixes \(q^*=-q\) between the two temperatures. Repeated lattice marks reduce via \(\sigma^2=1\). Odd expectations vanish in the symmetric reference states. CIM's full-plane two-point theorem covers both mass signs, and its bounded-domain multipoint theorem supplies the wired even moments at negative mass in a smooth domain used below. [Park, definition of the finite measure and Theorem 1](https://arxiv.org/pdf/2211.13468#page=2) · [CIM, Theorems 1.1 and 1.3, Remark 1.4 and equation (2.4)](https://arxiv.org/pdf/2104.12858#page=4) · [Planar convention and erratum](PLANAR_DUAL_IDENTIFICATION_20261121.md)

**Proposed Lemma 3 (uniform source moments).** In the square \(D=(0,k)^2\) at fixed integer \(k\), use \(h\) independent reference layers, each with either full-plane, free, or plus boundary. Sum a horizontal window field over the layers and a vertical interaction over its \(h-1\) interfaces. For bounded \(x,\lambda,y\), the exponential moments of the scaled sources and their power series are bounded uniformly in \(a\) at fixed \(h,k\). The same estimates hold for any bounded multiple of their absolute values.

*Proposed argument.* First bound a single conditional mean in an interior disc of physical radius \(r\le1\). Any exterior spins give a mean of absolute value at most the plus-boundary mean by ferromagnetic boundary monotonicity and spin flip. Let \(n=\lfloor r/a\rfloor\), \(|x|\le X\). Then \(K_a\le K_{\rm sq}+(X+1)/n\) for \(n\ge1\). Shrink the disc to a smooth-disc approximation of comparable size contained in it. Choose a second site at distance comparable to \(r\), with both sites in the interior and interchanged by half-turn symmetry of the smaller disc about their midpoint. The product of their equal plus means is bounded by their plus two-point function, by Griffiths' inequality. After rescaling by \(n\), the larger ferromagnetic coupling corresponds to a fixed negative mass, with the \(1+O(1/n)\) mesh adjustment above. The wired even two-point function in this disc is the plus two-point function and CIM's smooth-domain theorem bounds it by \(C_X n^{-1/4}\). Bounded \(n\) is covered by \(|\sigma|\le1\). The conditional mean is thus bounded by \(C_X(a/r)^{1/8}\).

Each ordered source insertion has one layer label \(j\), or an interface label \((j,j+1)\). A field insertion contributes one spin and a factor \(a^{15/8}\), an interface contributes two spins and \(a^{7/4}\). In a Riemann sum with cell area \(a^2\), this leaves one factor \(a^{-1/8}\) per spin. For insertion locations \(u_i\in D\), set \(r_i=\min(1,\operatorname{dist}(u_i,\partial D),\min_{\ell\ne i}|u_i-u_\ell|)\), omitting the last minimum at order one. In each layer condition on the outside of disjoint, nonadjacent discs of radii at most \(r_i/8\) about the rounded marks with \(r_i>16a\), reducing radii by a fixed factor if needed. No such disc contains another mark. For the remaining marks use \(|\sigma|\le1\), including repeated lattice positions. One layer occurrence contributes at most \(C_X r_i^{-1/8}\). The normalized product across layers is bounded by \(C_X^{2n}\prod_i r_i^{-1/4}\). The squared-norm bound in CSZ Lemma 8.3 gives
\[
  \int_{D^n}\prod_{i=1}^n r_i^{-1/4}\,d^{2n}u
          \le C_k^n(n!)^{1/4}.
 \tag{6}
\]
Capping the distances at 1 changes the constant by a factor depending on the diameter of \(D\). Including the at most \(2h-1\) label choices at each insertion preserves the factorial exponent. The exponential series converges at every fixed complex source. For absolute exponential moments use both signs for each of the field and interface sums and bound each exponential by the same absolute series. [Caravenna, Sun and Zygouras, Lemma 8.3, equation (8.16)](https://ems.press/content/serial-article-files/32169?nt=1#page=53)

## 3. The finite observation window

For \(B\subset\mathbb Z^2\) finite and \(h\) layers define the two sources
\[
  V_B=\sum_{z\in B}\sum_{j<h}\sigma_{z,j}\sigma_{z,j+1},
  \qquad S_B=\sum_{z\in B}\sum_{j=1}^h\sigma_{z,j},
 \tag{7}
\]
where interface labels run from 1 to \(h-1\). For a planar boundary law \(b\) put \(M_b(B;E)=\mathbb E_b^{\otimes h}\exp(t_aV_E+H_aS_E)\), \(E\subset B\). In \(M_\infty\) the sources act only in \(E\) and the reference plane is infinite. Take integer \(n=\lfloor1/a\rfloor\), \(B=\{1,\ldots,kn-1\}^2\).

**Proposed Lemma 4 (window limit).** For fixed \(k,h,x\) the functions \(M_\infty(B;B)\) converge to a finite positive \(\mathcal M_{h,k,x}(\lambda,y)\) for real \((\lambda,y)\).

*Proposed argument for \(x\ne0\).* For each ordered list of source labels \(\tau_1,\ldots,\tau_q\), let \(I_j=\{i:\tau_i\text{ contains layer }j\}\). Write \(s_{\tau_i}=y\) for a field insertion and \(s_{\tau_i}=\lambda\) for an interface. Let \(G_x^{(q)}\) be the limiting \(q\)-spin correlation of a symmetric planar reference layer with the axial factor \(a^{-q/8}\) included. Take \(G_x^{(0)}=1\) and all odd terms zero. Independence gives
\[
 \mathcal M_{h,k,x}(\lambda,y)=
 \sum_{q=0}^\infty\frac1{q!}
 \sum_{\tau_1,\ldots,\tau_q}
  \Big(\prod_{i=1}^{q}s_{\tau_i}\Big)
  \int_{D^q}\prod_{j=1}^h
      G_x^{(|I_j|)}\big((u_i)_{i\in I_j}\big)\,d^{2q}u.
 \tag{8}
\]
The factors are per **layer**. Two consecutive interfaces have a common layer and use the corresponding multipoint function there. Park's theorem gives convergence away from collisions. Equation (6) controls their neighbourhoods and the series. Extending cellwise spin fields to \(D\) changes either integrated source by a quantity tending to zero uniformly in the spins, since the symmetric difference of the windows contains \(O_k(1/a)\) lattice sites.

*Proposed argument for \(x=0\).* We give a construction using the critical full-plane field. Write \(\varphi_{a,j}(u)=a^{-1/8}\sigma_{[u/a],j}\) on axial cells and \(C_{a,x}(u,v)=\mathbb E\varphi_{a,j}(u)\varphi_{a,j}(v)\). On \(D^2\) these kernels converge in \(L^2\) to \(g_x(u-v)\) at every fixed \(x\), including zero. In the full plane the disc argument about the two marks needs only their separation, giving the integrable-square majorant \(C_X\min(1,|u-v|)^{-1/4}\) for the kernels. The full-plane two-point asymptotic also converts the normalization by a fixed-separation covariance in Section 4 of Camia, Garban and Newman to a constant multiple of the axial normalization used here. For any finite grid partition of \(D\), block integrals of the critical fields converge jointly in distribution by the full-plane magnetization-field theorem. To pass from smooth tests to indicators, approximate the indicators on \(D\) in \(L^2\). The variance of the test-function error is bounded by the uniformly bounded operator norm of \(C_{a,0}\) times its squared \(L^2\) error. Replacing a smooth test at the lattice point by its cell average costs \(O(a^{7/8})\). [Camia, Garban and Newman, Theorem 1.2](https://arxiv.org/pdf/1205.6610) · [CIM, Theorem 1.1](https://arxiv.org/pdf/2104.12858#page=4)

Let \(P\) be the \(L^2(D)\) projection onto constants on the grid blocks, \(Q=I-P\), and \(Y_{a,j}=\int_D\varphi_{a,j}\varphi_{a,j+1}\). The block approximation uses \(Y_{a,j,P}=\int_D(P\varphi_{a,j})(P\varphi_{a,j+1})\). Independence of the two symmetric planes and orthogonality give
\[
 \mathbb E|Y_{a,j}-Y_{a,j,P}|^2
       =\|Q C_{a,x}Q\|_{\rm HS}^2.                                   \tag{9}
\]
Here \(\|\cdot\|_{\rm HS}\) is the Hilbert–Schmidt norm. First take \(a\downarrow0\) at fixed \(P\), then refine nested grids so \(P\to I\) strongly. Approximation of the limiting kernel by finite-rank kernels makes the right side tend to zero. The finite-grid observables are polynomials in jointly convergent block integrals in \(h\) independent layers. Consequently all sources in (7), with their respective powers of \(a\), have a unique joint limiting law. Lemma 3 gives uniform integrability of the exponentials and proves the window limit at criticality. Positivity of each limit follows also from Jensen's inequality, since the reference source observables are centered.

## 4. Passing to infinite area and thickness

We prove a uniform estimate at real parameters \(|x|\le X,\ 0\le\lambda\le L_0,\ |y|\le Y_0\). Spin flip allows \(y\ge0\) below. Let \(f,+\) denote the free and exterior-plus planar laws on \(B\). Expand each new field or bond term using its hyperbolic cosine and tangent. All coefficients are nonnegative. The first and second Griffiths inequalities give
\[
 M_f(B;B)\ \le M_\infty(B;B)\ \le M_+(B;B).
 \tag{10}
\]
For each even monomial the free finite-box expectation increases on adding further ferromagnetic bonds, and pinning exterior spins plus gives the upper comparison. Odd monomials in symmetric layers vanish. [Kelly and Sherman, correlation inequalities](https://doi.org/10.1063/1.1664600)

**Proposed Lemma 5 (horizontal boundary).** For \(k\ge10\) there is \(C=C(X,L_0,Y_0)\), independent of \(k,h,a\) at sufficiently small \(a\), such that
\[
 0\le \log M_+(B;B)-\log M_f(B;B)\le C h k.                         \tag{11}
\]

*Proposed argument.* Put \(Q_0=\{3n+1,\ldots,(k-3)n-1\}^2\). In a single free, untilted planar layer the probability of a nearest-neighbour plus-spin circuit around \(Q_0\), at positive lattice distance from it and the exterior, is at least \(\exp(-C_X k)\). In FK variables \(p_b=1-e^{-2K_a}\) gives \(n|p_b-p_{b,c}|\le C_X\). The near-critical rectangle theorem gives a positive open-crossing probability for aspect ratios 1 and 2 under every boundary wiring. Along each of the four sides of the core take a strip of width \(n\) between distances \(n\) and \(2n\) from the exterior. Require long crossings in \(2n\times n\) rectangles shifted by \(n\), and transverse crossings in their overlaps. Join adjacent strips in their common corner squares. Positive association gives probability at least \(c_X^{Ck}\) for these \(O(k)\) conditions. The four strip crossings give a closed open walk of nonzero winding about the core, hence a surrounding simple circuit. Its FK cluster, chosen from the edges alone, has probability \(1/2\) to receive the plus sign in the free Edwards–Sokal coupling. [Duminil-Copin, Garban and Pete, Theorem 1.3](https://arxiv.org/pdf/1111.0144#page=3) · [Edwards and Sokal](https://doi.org/10.1103/PhysRevD.38.2009)

Reveal the boundary spins of \(B\), then repeatedly reveal all unseen neighbours of revealed *negative* spins until the queue empties. A complete exploration history imposes conditions only on revealed spins. Every exterior neighbour of the remaining unseen set \(U\) is positive. A surrounding plus circuit ensures \(Q_0\subset U\). For each successful history the conditional law in \(U\) is its plus law by the spatial Markov property. Equivalently this law is obtained from the \(B,+\) law by pinning \(B\setminus U\) plus, since this imposes exactly the same neighbours on \(U\). The conditional expectation of each spin monomial in \(Q_0\) is nonnegative and at least its expectation in \(B,+\). Take the \(h\) independent histories and expand the sources with nonnegative coefficients. The exponential on the complement of success is positive. Thus
\[
 M_f(B;B)\ge M_f(B;Q_0)\ge e^{-C_Xhk}M_+(B;Q_0).
 \tag{12}
\]
The first inequality increases nonnegative bonds and fields in the annulus.

Keep the sources in \(Q_0\) and interpolate both annular sources from zero to their full values along a straight line. The derivative of the log partition function is a nonnegative linear combination of one-spin and vertical-pair expectations. It increases on pinning plus all annular rows and columns with index a multiple of \(n\). Integrate this comparison before removing the pinning parameter. In the pinned difference the core and its boundary weights cancel. The annulus has \(k^2-(k-6)^2\) cells of side \(n-1\) with exterior-plus law, and \(O(kn)\) pinned sites per layer. The latter contribute at most \(Chk(t_a+H_a)/a\). In each cell split the interaction exponential into odd interfaces, even interfaces and the single-layer fields. Hölder's inequality with exponents 3 and layer independence bound its logarithm by
\[
  \frac{h-1}{3}\log\mathbb E_{+}^{\otimes2} e^{3t_a V_{\rm cell}^{(2)}}
  +\frac h3\log\mathbb E_+e^{3H_a S_{\rm cell}^{(1)}} .
\]
Lemma 3 gives \(O(h)\) per cell uniformly in \(a\). The pinned-site term is \(O(hk)\) since \((t_a+H_a)/a=O(a^{3/4})\). Together with (12) this proves (11). All comparisons concern source-dependent log ratios. In particular, they retain their uniformity after the pressure rescaling.

Write \(D(t,H)=p(K_a,t,H)-p_2(K_a,0)\) and let \(D_h(t,H)\) be the corresponding pressure increment per spin in a stack of \(h\) layers with open top and bottom and infinite horizontal area. Put \(N=kn-1\). Tiling the horizontal plane by free \(N\times N\) squares gives a lower bound by turning on the sources after cutting their horizontal boundary bonds. For the upper bound interpolate the same sources after pinning rows and columns at spacing \(N+1\). There are \(2N+1\) pinned sites per planar period. The source derivatives on these sites are bounded by \(hH_a+(h-1)t_a\) per site in the interpolation with unit parameter range. It follows that
\[
 \frac{\log M_f(B;B)}{hN^2}\le D_h(t_a,H_a)\le
 \frac{\log M_+(B;B)+(2N+1)[(h-1)t_a+hH_a]}{h(N+1)^2}.            \tag{13}
\]
Both bounds follow first on horizontal tori tiled exactly by the corresponding periods and then in the area limit. The grid term in (13) divided by \(a^2\) is \(O((a^{3/4}+a^{7/8})/k)\).

For the height comparison fix \(h\ge2\) and a periodic height divisible by \(h\). Omit every \(h\)-th interface at each of its \(h\) offsets. In the reference measure of independent planar layers, the geometric mean of the resulting exponentials at coupling \(t\) is the exponential at \((1-1/h)t\). All \(h\) exponentials contain the complete uniform field. Taking expectations and applying Hölder, then adding the omitted ferromagnetic interfaces for the opposite inequality, gives
\[
  D((1-1/h)t,H)\le D_h(t,H)\le D(t,H).
\]
Convexity in \(t\), with successive intervals of lengths \(t/h\) and \(t\), gives
\[
  0\le D(t,H)-D_h(t,H)\le [D(2t,H)-D(t,H)]/h.                     \tag{14}
\]
The height-two upper comparison gives \(D(2t_a,H_a)\le D_2(4t_a,H_a)\). Apply just the pinned unit-cell upper bound in (13) at \(k=1,h=2\), and use Lemma 3. This yields \(D(2t_a,H_a)\le C a^2\) with \(C\) independent of \(a\). The horizontal size and height of the physical lattice have already tended to infinity at fixed \(a\).

For each fixed \(h,k\) the upper and lower limits of (1) lie within \(C(k^{-1}+h^{-1})\) of
\[
 b_{h,k,x}(\lambda,y)=\frac{\log\mathcal M_{h,k,x}(\lambda,y)}{hk^2}.
 \tag{15}
\]
Indeed \(aN\to k\) and equations (10)–(14) control all replacements. The difference of the upper and lower limits is at most \(2C(k^{-1}+h^{-1})\), which can be made arbitrarily small. This proves full-sequence existence in (1) and gives the error bound \(|\Psi-b_{h,k,x}|\le C(k^{-1}+h^{-1})\).

## 5. Continuity, convexity and nonzero field

Spin flip in every layer gives evenness in \(y\). For fixed \(x\) the logarithm of the finite-volume partition function is jointly convex in the two linear parameters \(\lambda,y\), by Hölder. The subtracted term is independent of them, and pointwise limits preserve this inequality. The temperature-dependent background in (1) changes with \(x\). Equation (2) follows by substituting \(a'=da\) in exactly the same lattice pressure.

The planar two-point scaling kernel \(g_x\) depends continuously on \(x\) in \(L^2(D^2)\). The full-plane massive kernels are smooth at positive separation. Spatial scaling expresses each sign branch as \(|x|^{1/4}g_{\operatorname{sgn}x}(|x|u)\). The common short-distance critical asymptotic in CIM Theorem 1.1 identifies their limits as \(x\to0\). The bound used before (9) gives dominated convergence. Here the Hilbert–Schmidt kernel on \(D^2\) is \((u,v)\mapsto g_x(u-v)\).

At a given mesh couple two planar FK configurations at thermal parameters \(x,x'\) by monotone coupling with wired boundary at infinity. Work first in a larger wired box and pass to a coupled infinite-volume subsequence. Assign independent fair signs to all clusters, including any wired cluster. This recovers the symmetric reference states. In each coarser cluster let \(w_i\) be the areas of fine clusters in \(D\) multiplied by \(a^{-1/8}\), \(W=\sum_i w_i\), and choose a maximizing \(j\) by a deterministic rule. Give the coarse cluster the sign of that fine cluster. Conditioned on both edge configurations, the signs on either side separately are independent and fair. For \(|f|\le1\), the two versions of \(\int_D f\varphi_a\) have conditional squared difference, averaged over signs, bounded for this cluster by
\[
   (W-w_j)^2+\sum_{i\ne j}w_i^2
       \le W^2-\sum_i w_i^2.
\]
The inequality uses \(\sum_{i\ne j}w_i^2\le w_j(W-w_j)\). Summing and averaging gives the integrated difference of the two connection kernels, \(\int_{D^2}|C_{a,x}-C_{a,x'}|\). This tends to \(\int_{D^2}|g_x-g_{x'}|\) as \(a\downarrow0\), then to zero as \(x'\to x\). Use this coupling independently in the finitely many layers. At fixed \(P\), block magnetizations agree in this limit in mean square and their products in mean absolute value. For the overlaps first use (9) with fixed \(P\), send \(a\downarrow0,\ x'\to x\), and then refine \(P\). Lemma 3 permits truncation of the exponentials uniformly on compact parameter sets. This proves the joint continuity of \(\mathcal M_{h,k,x}(\lambda,y)\), including at \(\lambda=0\). The uniform bound in (15) passes it to \(\Psi\). [CIM, Theorem 1.1](https://arxiv.org/pdf/2104.12858#page=4)

For \(y\ne0\), use the Lee–Yang circle theorem. On \(\operatorname{Re}y>0\) choose the branch of each normalized finite-volume log partition function real on the positive real axis. Its real part is bounded above by the corresponding normalized real pressure at \(\operatorname{Re}y\). First take the thermodynamic limit at fixed \(a\). On discs centered on the positive real axis with radius smaller than the centre, the Borel–Carathéodory inequality bounds the absolute value on smaller discs by the real-part upper bound and the centre value. Such smaller discs cover the half-plane. Normal families and equality on the positive real axis give the holomorphic thermodynamic limit. Apply the same argument to \(P_a\) using its real-axis convergence and monotonicity in nonnegative real field to bound the real parts on each compact set. The centre values are nonnegative on the positive axis. Cauchy's formula yields convergence of every fixed field derivative. Spin flip covers the negative real half-axis. Since \(\partial_y P_a=a^{-1/8}m\), (3) follows. [Lee and Yang, circle theorem](https://doi.org/10.1103/PhysRev.87.410)

## 6. The disordered-region pressure and its zero-field curvature

For \(x<0\), define \(\chi_{2,a}=\sum_z G_{2,a}(z)\). The planar susceptibilities satisfy \(a^{7/4}\chi_{2,a}\to C_x\), and the measures with masses \(a^{7/4}G_{2,a}(z)\) at \(az\) are tight as \(a\downarrow0\). To see this, identify \(G_{2,a}\) with the FK connection probability. Equation (8.6) of Duminil-Copin and Manolescu bounds it above by \(C\pi_1(R)^2e^{-c|z|/L(p_b)}\), with \(R=\min(|z|,L(p_b))\) for \(|z|\ge1\). At \(q=2\) their characteristic length has order \(a^{-1}\) at fixed \(x<0\), and the critical one-arm bound is \(C R^{-1/8}\). Thus the cellwise \(a^{-1/4}G_{2,a}\) is bounded by an integrable multiple of \(|u|^{-1/4}\) near zero and by \(C_x'e^{-c_x|u|}\) for \(|u|\ge1\). The diagonal cell has mass \(O(a^{7/4})\). Dominated convergence gives the stated total mass and tails. The change \(a'=|x|a\) gives \(C_x=|x|^{-7/4}C_{-1}\). [Duminil-Copin and Manolescu, Theorem 1.13 and equation (8.6)](https://doi.org/10.1017/fmp.2022.16) · [Duminil-Copin, Hongler and Nolin, Lemma 5.4](https://www.ihes.fr/~duminil/publi/RussoSeymourWelsh.pdf#page=25)

Here is an endpoint-preserving comparison for the coupled system. In a free finite box \(V\), let \(G(t)_{uv}=\langle\sigma_u\sigma_v\rangle_{t,0}\), keeping \(K_a\) fixed. Let \(A\) be the symmetric adjacency matrix of the vertical bonds, with one entry in each direction per bond. At zero field the Lebowitz four-spin inequality and Griffiths' inequality give the **entrywise** differential bounds
\[
        0\le G'(t)\le G(t) A G(t).
 \tag{16}
\]
Each term in the derivative is a covariance \(\operatorname{Cov}(\sigma_u\sigma_v,\sigma_i\sigma_j)\). Its two crossed pairings give the two directed entries of \(A\). With repeated indices the same estimate follows from \(\sigma_i^2=1\) and nonnegativity. [Lebowitz, *GHS and other inequalities*](https://www-fourier.ujf-grenoble.fr/~coquilll/files/Lebowitz_GHS74.pdf)

Where the series converges define \(R(t)=\sum_{n\ge0}t^nG(0)[A G(0)]^n\). It has nonnegative entries and \(R'=RAR\). For \(E=R-G\),
\[
 E'=R A E+E A G+(G A G-G'),\qquad E(0)=0.
\]
The integral equation has nonnegative coefficients and source, so positive successive iterations give \(G\le R\). Bound the finite-plane copies of \(G(0)\) by the infinite-plane \(G_{2,a}\), extend all positive spatial sums, then increase \(V\) to the whole lattice. For \(2t\chi_{2,a}<1\) this gives the pointwise bound
\[
 G_{3,a}(z,j)\le
     \sum_{n=0}^\infty t^n N_n(j)\,G_{2,a}^{*(n+1)}(z),
 \tag{17}
\]
where \(N_n(j)\) counts \(n\) signed unit vertical steps from 0 to \(j\). The \(\ell^1\) row norm also ensures convergence for every finite box under the same hypothesis. Borel et al.'s lattice comparison allows \(\tanh t\) in the sufficient susceptibility test. Equation (17) with \(t\) already gives the required strict limiting region.

For \(0\le2\lambda C_x<1\), put \(U_a(\theta)=a^{7/4}\sum_z e^{\theta|az|_\infty}G_{2,a}(z)\). The planar exponential envelope gives \(U_a(\theta)\to\int e^{\theta|u|_\infty}g_x(u)\,du=:U_x(\theta)\) for small \(\theta\ge0\), with \(U_x(0)=C_x\). Choose \(\theta,\gamma>0\) with \(2\lambda e^\gamma U_x(\theta)<1\). In (17) use the triangle inequality on the planar convolution and \(|j|\le n\), \(\sum_j N_n(j)=2^n\). This gives, for all sufficiently small \(a\),
\[
 a^{7/4}\sum_{z,j}e^{\theta|az|_\infty+\gamma|j|}G_{3,a}(z,j)
 \le \frac{U_a(\theta)}{1-2\lambda e^\gamma U_a(\theta)}.             \tag{17a}
\]
The right side is bounded independently of \(a\). Taking unit weights gives the upper bound in (4) for the upper limit. Removing vertical bonds gives the lower bound in (4) for the lower limit.

### Finite patches for the pressure

Set \(W=\{1,\dots,\lfloor L/a\rfloor\}^2\), \(B=W\times\{1,\dots,h\}\), \(L,h\ge1\), and let \(e\) be the upward step. Let \(V_B^\to=\sum_{u\in B}\sigma_u\sigma_{u+e}\) include the bonds leaving the top of \(B\). Let \(V_B^\circ\) retain only bonds with both endpoints in \(B\). In the product \(\mathbb E_0\) of disordered infinite planes define
\[
 S_B=\sum_{u\in B}\sigma_u,\quad
 b_{0,a}=\frac{\log\mathbb E_0 e^{t V_B^\to}}{a^2|B|},\quad
 b_{H,a}=\frac1{a^2|B|}\log
 \frac{\mathbb E_0e^{t V_B^\circ+H S_B}}{\mathbb E_0e^{t V_B^\circ}},
 \qquad t=t_a,\quad H=|y|a^{15/8}.
\]
There is \(D_{x,\lambda}<\infty\), independent of \(L,h,y\) and all sufficiently small \(a\), such that
\[
 0\le P_a(x,\lambda,y)-b_{0,a}-b_{H,a}
       \le D_{x,\lambda}(\lambda^2+y^2)(L^{-1}+h^{-1}).                \tag{17b}
\]

To prove the field comparison, put \(G=G_{3,a}\), \(\chi=\sum G\), and \(Q_B=|B|^{-1}\sum_{i,j\in B}G(i-j)\). Tiling by copies of \(B\), the local field log moment per site exceeds the single-block log moment per site by at most \(H^2(\chi-Q_B)/2\). Indeed, switch the block fields on successively and integrate the cross derivatives. FKG and GHS bound each mixed site derivative by zero and \(G(i-j)\), and each pair in different blocks occurs once. The large-box log moment per site tends to the uniform-field pressure increment by the finite-range surface bound. The single-block moment here still uses the full coupled zero-field state. To compare it to \(b_{H,a}\), interpolate all vertical bonds having an endpoint outside \(B\), leaving the horizontal bonds intact. For each such bond \(uv\), GKS and GHS give
\[
 0\le\langle\sigma_u\sigma_v\rangle_H-\langle\sigma_u\sigma_v\rangle_0
 \le m_u(H)m_v(H),\qquad m_u(H)\le H\sum_{i\in B}G(u-i).
\]
Here the field is supported in \(B\), and the covariance at nonnegative field is at most its zero-field value. Assign each removed bond to one exterior endpoint \(u\) and bound the other magnetization by \(H\chi\). Each exterior site is assigned at most two bonds. The per-site error from this interpolation is at most \(2tH^2\chi(\chi-Q_B)\). The block overlap fractions and (17a) give \(a^{7/4}(\chi-Q_B)\le C_{x,\lambda}(L^{-1}+h^{-1})\). Both bounds were obtained by finite free-box comparison before taking the thermodynamic limit. [Nonuniform-field GHS, Theorem 1.5](https://arxiv.org/pdf/1205.6612#page=3)

For the zero-field term assign each upward bond to the block containing its lower endpoint. Cross derivatives between two such bonds are bounded below by zero and, by the Lebowitz inequality, above by \(K(r)=G(r)^2+G(r+e)G(r-e)\) for their displacement \(r=(z,j)\). The per-site error from retaining single-block log moments is at most \(t^2\sum_r K(r)(1-|B\cap(B-r)|/|B|)/2\). The lost fraction is bounded by \(2|z|_\infty/\lfloor L/a\rfloor+|j|/h\). For sufficiently small \(\theta,\gamma>0\), (17) and Young's convolution inequality give
\[
 a^{3/2}\sum_r e^{2\theta|az|_\infty+2\gamma|j|}G(r)^2\le C_{x,\lambda}.
\]
Indeed, with \(g_a(z)=e^{\theta|az|_\infty}G_{2,a}(z)\), the weighted \(\ell^2\) norm of the \(n\)-th convolution term is at most \((2te^\gamma\|g_a\|_1)^n\|g_a\|_2\). The ratio has a mesh-uniform margin below 1 by (17a), and \(a^{3/2}\|g_a\|_2^2\) is bounded by the planar tail estimate. Applying \(2uv\le u^2+v^2\) to the shifted product and multiplying by \(t^2/a^2=\lambda^2a^{3/2}\) proves the zero-field part of (17b).

It remains to take the limit of each patch at fixed \(L,h\). The integrals of the single-plane spin field over any finite set of grid blocks converge jointly in law. For each joint moment use Park's theorem for separated marks on the positive-mass free spin lattice. The Wick pairing upper bound, proved below including repeated lattice marks, is integrable on the window since each point in a pairing occurs once and the two-point factors have at worst the singularity \(|u-v|^{-1/4}\). The resulting moments determine the joint law by the Gaussian moment bounds for each linear combination of block integrals. Apply this independently in the finitely many layers. Project the spin fields onto successively finer grid blocks. Equation (9) and convergence of the planar two-point kernels in Hilbert–Schmidt norm imply that their neighbouring-layer overlaps are approximated in mean square. Thus the linear and overlap sources converge jointly in law. [Park, Theorem 1](https://arxiv.org/pdf/2211.13468#page=3) · [Planar spin and mass conventions](PLANAR_DUAL_IDENTIFICATION_20261121.md)

For uniform integrability choose \(p>1\) so that \(2p\lambda C_x<1\). In each scalar power of \(p(tV+HS)\), expand the finite sum and bound the moment in each independent plane by the Wick moment of a Gaussian plane with the same covariance \(\Gamma_W\). With \(A\) the open layer-path adjacency matrix, the Gaussian quadratic-form matrix is \(T=pt A\otimes\Gamma_W\). It satisfies \(\|T\|\le2p\lambda C_a<\rho<1\) uniformly for small \(a\), \({\rm tr}\,T=0\), and \({\rm tr}\,T^2\le2h(pt)^2|W|\sum_z G_{2,a}(z)^2=O(1)\). The squared norm of its linear coefficient vector is at most \((pH)^2(h+1)|W|\chi_{2,a}=O(1)\). Each constant here may depend on the fixed window and parameters. The Gaussian log moment is \(-\frac12\log\det(I-T)+\frac12 b^\top(I-T)^{-1}b\) and is uniformly bounded. Either sign of the whole scalar Gaussian exponent has a finite moment, which permits summing its integrated scalar power series. Consequently both patch log moments converge. Now take \(L,h\to\infty\) in (17b) to obtain the full pressure limit. Convexity and evenness follow at once from (1). [Detailed patch estimate, finite checks and limit order](DISORDERED_PATCH_PRESSURE_20261121.md)

### Identification of the field curvature

To identify the common limit let \(B'=[1,N']^2\times[1,h]\) with integer sites and \(N'=\lfloor L/a\rfloor\). In the infinite zero-field free state put \(S=\sum_{v\in B'}\sigma_v\), \(Q_{B'}=\langle S^2\rangle/|B'|\). Translation invariance gives
\[
 Q_{B'}=\sum_{z,j}G_{3,a}(z,j)
 (1-|z_1|/N')_+(1-|z_2|/N')_+(1-|j|/h)_+.
\]
One minus the product of the three overlap fractions is at most \(2|z|_\infty/N'+|j|/h\). Equation (17a) thus gives \(0\le a^{7/4}(\chi_3-Q_{B'})\le D_{x,\lambda}(L^{-1}+h^{-1})\) when \(L,h\ge1\) and \(N'\ge L/(2a)\). Fix \(L,h\) so that this error is at most \(\epsilon\). Write \(\Delta_Hp=p(K_a,t_a,H)-p(K_a,t_a,0)\). In the zero-field state, tile by translates of \(B'\). Expand the field factors with nonnegative coefficients for \(H\ge0\) and use Griffiths' inequality to obtain supermultiplicativity of the block moments. The log expectation of the field supported on a large box divided by its volume tends to \(\Delta_Hp\) at fixed \(a\), by cutting boundary bonds in numerator and denominator. Within one block retain \(1+H^2\langle S^2\rangle/2\), using symmetry and positivity of the remaining even terms. In a finite free box the GHS inequality bounds the real positive-field susceptibility by its zero-field value, whose volume average is bounded by \(\chi_3\). Integrating the upper bound twice, using spin flip, and taking the box limit gives
\[
 |B'|^{-1}\log\big(1+H^2|B'|Q_{B'}/2\big)
       \le\Delta_Hp\le H^2\chi_3/2.                                \tag{18}
\]
At each mesh covered by (17), the upper bound and convexity give zero right derivative at zero field. [Griffiths, Hurst and Sherman, concavity of magnetization](https://doi.org/10.1063/1.1665211)

Let \(U,V_0\) be the upper and lower limits of \(a^{7/4}\chi_3\), and put \(D_y=Q(y)=\Psi(x,\lambda,y)-\Psi(x,\lambda,0)\), the limit of the real-field pressure increments established above. Apply the lower inequality in (18) along a subsequence attaining \(U\) and the upper one along a subsequence attaining \(V_0\). At fixed \(L,h\),
\[
  (hL^2)^{-1}\log\big(1+y^2hL^2(U-\epsilon)_+/2\big)
           \le D_y\le y^2 V_0/2 .
\]
Let \(y\to0\) while \(L,h\) are held fixed, then \(\epsilon\downarrow0\). This gives \(U=V_0\) and \(2D_y/y^2\to U\). At every finite volume the scaled field derivative is Lipschitz with constant \(X_a\) by GHS and spin flip. This bound is uniform in small \(a\) by (17). Passing the resulting bounds on second differences to the thermodynamic and mesh limits gives \(Q\) a locally Lipschitz first derivative. To see that the ordinary second derivative at zero exists, convexity first gives \(D'_0=0\). For \(y>0\), bound \(D'_y\) by the slopes of the chords from \((1-\delta)y\) to \(y\) and from \(y\) to \((1+\delta)y\). Dividing by \(y\) and then taking \(y\downarrow0,\ \delta\downarrow0\) gives \(D'_y/y\to U\). Use evenness on the other side. This proves (4).

**Proof of Proposition A.** The planar two-point envelope at the beginning of this section implies, uniformly for \(0<a<a_x\) and \(R\ge1\),
\[
 a^{7/4}\sum_{|az|_\infty>R}G_{2,a}(z)\le C e^{-cR},\qquad
 a^{3/2}\sum_z G_{2,a}(z)^2\le C,
\]
with \(C,c>0\) depending on \(x\). Put \(W=\{z:|az|_\infty\le R\}\), \(C_{a,R}=a^{7/4}\sum_{w\in W}G_{2,a}(w)\), and \(V_W=\sum_{w\in W}\sigma_w\tau_w\) for two independent full-plane layers. By GKS, the contribution to \(\chi_3\) from one neighbouring plane dominates the contribution obtained by retaining only the vertical bonds joining these two planes over \(W\). In that two-plane problem expand the ordinary exponential in the numerator of each correlation. The coefficients are nonnegative. Summing its one-bond terms over all endpoints in the neighbouring plane gives \(t_a\chi_{2,a}\sum_{w\in W}G_{2,a}(w)\). Make a separate comparison with the other neighbour. The source plane contributes at least \(\chi_{2,a}\), hence
\[
 C_a+\frac{2\lambda C_a C_{a,R}}{\mathbb E e^{\lambda a^{7/4}V_W}}
       \le X_a(\lambda)\le\frac{C_a}{1-2\lambda C_a}.                 \tag{19}
\]
The finite number of tilted bonds allows the two independent reference planes in (19) to be obtained by taking free-box limits at fixed \(a,R\).

Set \(b_{a,R}=a^{7/2}\sum_{u,v\in W}G_{2,a}(u-v)^2\le C'R^2\). In one zero-field plane the random-current switching lemma bounds every \(2k\)-spin moment by the sum over pairings of products of its two-point functions. Indeed, with source set \(A\) and a second sourceless current, the component of a distinguished source contains another source. Sum the possible connection indicators and switch their endpoint pair, then induct on \(|A|\). Identical marks can first be paired using \(\sigma_u^2=G_{2,a}(0)=1\). In the two-copy expansion the planar moment is squared. Cauchy–Schwarz bounds the squared pairing sum by \((2k-1)!!\) times the sum of its squared terms. Summing each squared pairing over all marks gives \(k\) independent factors of \(\sum_{u,v\in W}G_{2,a}(u-v)^2\). Odd overlap moments vanish by flipping one plane. Therefore for \(\lambda^2 b_{a,R}<1\),
\[
 1\le\mathbb E e^{\lambda a^{7/4}V_W}
 \le\sum_{k\ge0}\frac{((2k-1)!!)^2}{(2k)!}(\lambda^2 b_{a,R})^k
 =(1-\lambda^2b_{a,R})^{-1/2}.                                      \tag{20}
\]
[Duminil-Copin and Tassion, switching Lemma 2.5](https://arxiv.org/pdf/1502.03050#page=12)

Choose \(R=\max(1,2c^{-1}\log(1/\lambda))\) for small positive \(\lambda\). Then \(C_a-C_{a,R}=O_x(\lambda^2)\) and the inverse denominator in (19) is at least \(1-O_x(\lambda^2[1+\log(1/\lambda)]^2)\). The lower bound in (19) differs from \(C_a+2\lambda C_a^2\) by at most \(O_x(\lambda^3[1+\log(1/\lambda)]^2)\) in the downward direction. The upper bound exceeds it by \(4\lambda^2 C_a^3/(1-2\lambda C_a)\). Since \(C_a\to C_x\), these two estimates imply (A) uniformly. The fixed-\(\lambda\) convergence in (4) now gives (5). [Expanded proof and finite replay](JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md)

### Proof of Proposition A.1

Write \(G=G_{2,a}\) for the uncoupled planar two-point function and \(G_j(z)=\langle\sigma_{0,0}\sigma_{z,j}\rangle\) for that of the full stack. Set \(U_j=s\sum_zG_j(z)\), so \(X_a=\sum_j U_j\). The planar tail used in (17a) gives positive \(\theta,B\), depending on fixed \(x<0\), for which \(s\sum_z e^{\theta|az|_\infty}G(z)\le B\) at all sufficiently small meshes. Take \(\lambda\) small enough that \(q=2\lambda B\le1/2\). The planar convolution bound (17), with the exponential weight distributed along the successive displacements, gives
\[
 U_j^\theta:=s\sum_z e^{\theta|az|_\infty}G_j(z)
       \le Bq^{|j|}/(1-q).
 \tag{A.1d}
\]
Indeed a vertical walk ending at \(j\) takes at least \(|j|\) steps, and there are at most \(2^n\) walks of length \(n\). This bounds the sum over \(|j|\ge3\) by \(O_x(\lambda^3)\).

For \(k=1,2\), exactly one walk reaches \(+k\) in \(k\) steps. Every other walk takes at least \(k+2\) steps. Summing (17) without spatial weights therefore gives \(U_k\le\lambda^k C_a^{k+1}+O_x(\lambda^{k+2})\). For the lower bound retain only the vertical bonds in \(W_R=\{w:|aw|_\infty\le R\}\) at the \(k\) interfaces between layers \(0\) and \(k\). Removing the remaining bonds decreases correlations by Griffiths' inequalities. In independent infinite planes let \(V_i=\sum_{w\in W_R}\sigma_{w,i}\sigma_{w,i+1}\) and \(Z_k=\mathbb E_0\exp(\lambda s\sum_{i=0}^{k-1}V_i)\). In the numerator, take one bond from each interface. The \(k!\) orders cancel the Taylor factorial, and all other terms have nonnegative expectation. Restrict each of the first \(k\) planar displacements to \(W_{R/k}\) so every chosen bond lies in \(W_R\). Summing the unrestricted final displacement gives
\[
 U_k\ge \lambda^k C_a C_{a,R/k}^k/Z_k,\qquad
 C_{a,r}=s\sum_{w\in W_r}G(w).
\]
Hölder's inequality over the interfaces and (20) give \(Z_k\le(1-k^2\lambda^2b_{a,R})^{-1/2}\) when \(k^2\lambda^2b_{a,R}<1\), with \(b_{a,R}\le c_xR^2\) for \(R\ge1\). This comparison allows a layer shared by consecutive interfaces. Choose \(R=c'_xL_\lambda\) with \(c'_x\) large enough that \(C_a-C_{a,R/k}=O_x(\lambda^2)\) for both \(k\). Combining the two bounds and using vertical reflection gives \(U_{\pm k}=\lambda^k C_a^{k+1}+O_x(\lambda^{k+2}L_\lambda^2)\).

To evaluate \(U_0\), retain only the bonds over \(W_R\) between layers \(-1,0\) and \(0,1\). Denote the resulting source-plane sum by \(U_0^R\). In a finite free box interpolate the deleted bonds from zero to \(\lambda s\). The covariance for each bond is nonnegative by Griffiths' inequalities. The Lebowitz inequality in (16) bounds it above by two crossed products of correlations, each bounded by the corresponding correlation of the fully coupled infinite free state. For deleted bonds from \(j\) to \(j+1\) with horizontal positions in \(S\), summing the source-plane endpoint gives an upper bound
\[
 \lambda\big[U_j(S)U_{j+1}+U_{j+1}(S)U_j\big],\qquad
 U_j(S)=s\sum_{w\in S}G_j(w).
\]
Here the \(s\) in the observable and the \(\lambda s\) from the interpolation compensate the two factors \(s^{-1}\) in the planar sums. Translation invariance applies to the infinite-volume bounding correlations. One can first restrict the endpoint to a finite set, then increase the free boxes, then sum all endpoints by monotone convergence. For \(j=-1,0\), use \(S=W_R^c\) and \(U_j(S)\le e^{-\theta R}U_j^\theta\). At all other heights use the whole plane. The contribution there is bounded by a constant times \(\lambda\sum_{j\ne-1,0}q^{|j|+|j+1|}=O_x(\lambda^4)\). Thus, uniformly in \(a,R\),
\[
 0\le U_0-U_0^R\le c_x\big(\lambda^2e^{-\theta R}+\lambda^4\big).
 \tag{A.1e}
\]

Write \(V=V_{-1}+V_0\), \(Z_R=\mathbb E_0 e^{\lambda sV}\) and \(N_R=s\sum_z\mathbb E_0[\sigma_{0,0}\sigma_{z,0}e^{\lambda sV}]\) in the three independent planes. The tilt has finitely many bonds at fixed \(a,R\), so \(U_0^R=N_R/Z_R\). Flipping both outer layers makes the two series even. Every coefficient is nonnegative by Griffiths' inequalities, and the endpoint sum follows by monotone convergence of the coefficients. Set \(\lambda_R=c/(1+R)\), taking \(c=c(x)>0\) small enough that \(2\lambda_R B\le1/2\) and \(4\lambda_R^2 b_{a,R}\le1/2\). Cauchy–Schwarz on the two interfaces and (20) give \(Z_R(\lambda_R)\le\sqrt2\). By (A.1d), \(N_R(\lambda_R)\le Z_R(\lambda_R)U_0(\lambda_R)\le c_x\). For \(0\le\lambda\le\lambda_R/2\), the sum of all terms of degree at least four in either series is therefore \(O_x((\lambda/\lambda_R)^4)\). Both quadratic coefficients are \(O_x(\lambda_R^{-2})\). Dividing by \(Z_R\ge1\) gives
\[
 U_0^R=C_a+\lambda^2D_{a,R}+O_x(\lambda^4(1+R)^4),\quad
 D_{a,R}=s^3\!\!\sum_{u,v\in W_R,\ z\in\mathbb Z^2}\!\!
 G(u-v)\big[S_{4,a}(0,z,u,v)-G(z)G(u-v)\big].
 \tag{A.1f}
\]
A choice of one bond from each interface has odd parity in both outer planes. Two bonds from one interface give two choices of the outer plane, canceling \(1/2!\). The product subtracted in (A.1f) comes from the normalization \(Z_R\).

Griffiths' and Lebowitz' inequalities bound the summand in (A.1f) between zero and
\[
 G(u-v)G(u)G(z-v)+G(u-v)G(v)G(z-u).
\]
In each product the three displacements form a tree on the four marks. Summing in these three independent coordinates gives \(C_a^3\) per product after multiplication by \(s^3\). If either \(u\) or \(v\) lies outside \(W_R\), a displacement on the path from the origin to that point has physical length at least \(R/2\). The planar exponential moment then gives \(0\le D_a-D_{a,R}\le c_xe^{-\theta R/2}\). Increase \(c'_x\) in \(R=c'_x L_\lambda\) so that this last exponential is \(O_x(\lambda^2)\). For all small \(\lambda\), \(\lambda\le\lambda_R/2\). Equations (A.1e) and (A.1f) give \(U_0=C_a+\lambda^2D_a+O_x(\lambda^4L_\lambda^4)\). Adding the four layers with \(|j|=1,2\) and the tail in (A.1d) proves (A.1b).

It remains to take the planar limit of \(D_a\). In the six-dimensional Riemann sum the cell volume is \(a^6\), and \(a^6a^{-3/4}=s^3\) supplies the normalization for the two- and four-spin factors together. Park's full-plane free-branch theorem gives their pointwise limits at distinct marks in the convention of Section 2. The two trees above also dominate cells with coincident lattice marks. For each tree, the scaled two-point factors on rounded cells are bounded by a common kernel of the physical displacement. One can take \(c_x|w|^{-1/4}\) for \(|w|\le1\) and \(c_xe^{-c'_x|w|}\) for \(|w|>1\), from the planar envelope at the start of Section 6 and \(G\le1\) within distance \(O(a)\). Each product of three kernels is integrable in the three independent tree displacements. The continuum collision sets have measure zero. Dominated convergence gives \(D_a\to D_x\) in (A.1a), and the tree sums give \(0\le D_x\le2C_x^3\). [Park, Theorem 1](https://arxiv.org/pdf/2211.13468#page=3) · [Duminil-Copin and Manolescu, equation (8.6)](https://doi.org/10.1017/fmp.2022.16)

For strict positivity, \(C_x>0\) gives a \(w_0\ne0\) with \(g_x(w_0)>0\). The planar exponential bound gives \(g_x(3^j w_0)\to0\) as \(j\to\infty\). Thus \(g_x(w)>g_x(3w)\) for some \(w=3^j w_0\). At distinct marks the lattice Griffiths inequality passes to the limit as \(S_{4,x}(0,z,u,v)\ge g_x(u)g_x(z-v)\). At \((z,u,v)=(3w,w,2w)\), evenness of \(g_x\) therefore bounds the integrand of (A.1a) below by
\[
 g_x(w)^2\,[g_x(w)-g_x(3w)]>0 .
\]
The lower bound as a function of \((z,u,v)\) uses only two-point functions. Their continuity off the diagonal gives a positive lower bound on a neighbourhood of this configuration of four distinct marks. The integrand is nonnegative everywhere off the diagonals by the other Griffiths pairing \((0,z),(u,v)\), so \(D_x>0\). Finally (A.1b), \(C_a\to C_x\), and \(\lambda L_\lambda^2\to0\) give (A.1c).

### Joint convergence on compact disordered sets

For \(x<0\), write \(d=|x|\). Equation (1), including its same-temperature background, gives the exact identity
\[
 P_a(x,\lambda,y)=d^2P_{da}(-1,\lambda d^{-7/4}, y d^{-15/8}).
\]
The strict condition is unchanged because \(C_x=d^{-7/4}C_{-1}\). At \(x=-1\), consider \([0,\lambda_0]\times[-Y,Y]\) and choose \(\lambda_1\) strictly between \(\lambda_0\) and \((2C_{-1})^{-1}\). Theorem 2 bounds the family \(P_a(-1,\lambda_1,Y+1)\) at small mesh. GKS and spin flip make \(P_a\) nondecreasing in \(\lambda\) and \(|y|\), with \(P_a(-1,0,0)=0\). Convex secants therefore bound the slopes on the rectangle by the value at this larger corner divided by the respective gaps \(\lambda_1-\lambda_0\) and 1. Equicontinuity and pointwise convergence give uniform convergence, including the edge \(\lambda=0\). The exact identity now gives joint compact convergence on \(\mathcal U\) and
\(\Psi(x,\lambda,y)=d^2\Psi(-1,\lambda d^{-7/4},y d^{-15/8})\). The normalized slice is locally Lipschitz by the same secants, giving the claim for \(\Psi\).

For (5a) let \(q_B=a^{7/4}\langle S_B^2\rangle^f/|B|\), \(v_B=a^2|B|\). In (18), use \(\log(1+w)\ge w-w^2/2\) and the overlap bound after (17a). This gives
\[
 0\le X_a-2F_a(y)/y^2
   \le D_1(L^{-1}+h^{-1})+\tfrac14 y^2v_B X_a^2.
\]
For \(0<|y|\le1\) choose \(L=|y|^{-1/2},\ h=\lceil L\rceil\), so \(v_B\le2L^3\). GHS and spin flip give \(0\le F_{a,\Lambda}''\le X_a\) on the whole real axis in finite free boxes. Thus both \(F_a\) and \(R_a=X_a y^2/2-F_a\) are even and convex in the thermodynamic limit, and \(F'_a\) is Lipschitz with constant \(X_a\). For \(0<y\le1/2\) use \(0\le R_a'(y)\le R_a(2y)/y\) to obtain the second estimate in (5a), then reflect to negative fields.

For compact-uniform constants in (17a) cover an allowed parameter compact by finitely many rectangles whose largest \(x,\lambda\) still obey the strict criterion. GKS bounds the two-point function throughout each rectangle by its value at that corner. This gives uniform \(D_1\) and \(X_a\) in (5a). At fixed nonzero \(y\), the first quotient converges locally uniformly in \((x,\lambda)\), and its distance to \(X_a\) is uniformly \(O(|y|^{1/2})\). Sending \(y\) to zero proves compact convergence of \(X_a\). Finally, on a slightly larger field interval both \(P_a\) and \(\Psi\) have field derivatives with the same Lipschitz bound. Approximate a derivative by a real secant at a fixed step, pass to the uniform pressure limit, then let the step vanish. This proves the uniform field-derivative assertion, including at zero. [Quantified bounds and additional referee checks](STAGE20_REFEREE_AUDIT.md)

### Differential susceptibility through zero field

**Proof of Corollary 2.2.** Fix \(E\) as in the statement. Write \(G=G_{3,a}\), \(\chi=\sum_rG(r)\). By (17a) and the compactness argument above there are common \(\theta,\gamma,M>0\) such that \(a^{7/4}\sum_{r=(z,j)}e^{\theta|az|_\infty+\gamma|j|}G(r)\le M\) for all sufficiently small \(a\). For \(H=ya^{15/8}>0\), apply a field on a finite set \(B\) containing the origin. Put \(S_B=\sum_{v\in B}\sigma_v\). Then
\[
 \frac{m(H)}{H}
 \ge \frac{\langle\sigma_0 e^{HS_B}\rangle_0^f}{H\langle e^{HS_B}\rangle_0^f}
 \ge \Big(\sum_{v\in B}G(v)\Big)\exp[-H^2|B|\chi/2].                 \tag{21}
\]
For the first inequality, put \(B\) inside a free cube \(D\). Each interior translate of \(D\) in a larger free cube has central uniform-field magnetization at least that of \(D\) with field \(H{\bf1}_B\), by GKS. Average over all sites, take the larger-cube limit, then increase \(D\). The boundary fraction vanishes, the pressure is differentiable, and the tilt on \(B\) has finite support. For the second inequality, the exponential numerator has linear coefficient \(\sum_{v\in B}G(v)\) and nonnegative higher coefficients by spin flip and GKS. Nonuniform-field GHS gives \((\log\langle e^{uS_B}\rangle_0^f)''\le |B|\chi\) for \(u\ge0\), first in free cubes and then by the finite-support limit. Integrate twice from zero. [Finite-graph GHS, Theorem 1.5](https://arxiv.org/pdf/1205.6612#page=3)

Use \(B=\{(z,j):|az|_\infty\le R,\ |j|\le R\}\), \(R\ge1,\ a\le1\). Its missing scaled two-point mass is at most \(Me^{-\kappa R}\), \(\kappa=\min(\theta,\gamma)\), and \(a^2|B|\le27R^3\). Equation (21), \(1-e^{-u}\le u\) and \(X_a\le M\) give
\[
 0\le X_a-F_a'(y)/y\le M e^{-\kappa R}+\tfrac{27}{2}M^2 y^2R^3 .
\]
Choose \(R=\max(1,2\kappa^{-1}\log(1/|y|))\). The same radius bounds the error for every \(0<v\le |y|\), which gives the pressure quotient in (5b) by integration. GHS makes \(F'_a\) concave on the positive axis, and Lee–Yang gives existence of \(F_a''(y)\) there. Hence \([F'_a(2y)-F'_a(y)]/y\le F_a''(y)\le X_a\). Using \(F'_a(y)\le yX_a\) bounds \(X_a-F_a''(y)\) by \(2[X_a-F'_a(2y)/(2y)]\). Spin flip covers negative fields. The first quotient gives the ordinary second derivative \(F_a''(0)=X_a\).

For \(0<\delta\le |y|\le Y\), the thermodynamic \(F_a\) have uniformly bounded third derivatives. On a complex disc about a positive real field with radius smaller than its center, the finite-volume partition-function ratio is zero-free by Lee–Yang. Its logarithm divided by \(a^2|\Lambda|\) is chosen real on the positive axis. Its real part is bounded above by the real increment at \(\operatorname{Re}y\), at most \(M(\operatorname{Re}y)^2/2\) by GHS. Its center value is nonnegative. Borel–Carathéodory bounds its modulus on a smaller disc. Real thermodynamic convergence and normal families give convergence on these discs at fixed mesh. Cauchy's estimate on a finite cover of the interval supplies the uniform third-derivative bound, and reflection covers negative fields. A centered second difference with step \(s\) thus approximates \(F_a''\) with uniform error \(O_{\delta,Y,E}(|s|)\). Corollary 2.1 gives convergence of the real pressures, hence of the differences for fixed \(s\). Sending \(s\to0\) identifies their uniform limit with \(\partial_y^2\Psi\), by integrating twice. On \(|y|<\delta\), (5b) and compact-uniform convergence of \(X_a\) give the result through zero upon sending \(\delta\downarrow0\). The approximating real differences are jointly continuous in the parameters, so the limiting susceptibility is jointly continuous. [Lee and Yang, circle theorem](https://doi.org/10.1103/PhysRev.87.410) · [Fröhlich and Rodriguez, Proposition 7 and section 4](https://arxiv.org/pdf/1205.6643#page=12)

At fixed mesh this curvature equals \(a^{7/4}\sum_r\langle\sigma_0;\sigma_r\rangle_H^f\), with the semicolon denoting covariance. Indeed, the finite-box second derivative is the scaled variance per site. Each summand is between zero and \(G(r)\) by FKG, GHS and spin flip. For fixed displacement, the one- and two-spin expectations converge in the interior by GKS comparison with nested free boxes. The boundary fraction vanishes, and \(G\) is summable. The finite-box derivatives converge by the preceding holomorphic argument at \(H\ne0\), while at zero the sum is \(X_a\). [Expanded proof and finite check](STAGE21_LIMIT_AUDIT.md)

### Proof of Theorem 2.3

The estimate that supplies a uniform secant beyond \(\lambda_b(x)\) is
\[
 0\le p(K,t,H)-p(K,0,0)\le c\big(t^{8/7}+|H|^{16/15}\big)
 \quad(0\le K\le K_{\rm sq},\ t\ge0,\ t,|H|\text{ sufficiently small}).
 \tag{22}
\]
We prove it on free boxes using only their uncoupled, zero-field reference planes. Jensen's inequality gives the lower bound.

Let \(W\) be an \(n\times n\) square, \(d_i\) the maximum-norm distance of a vertex \(i\) to its exterior, and \(Q(i,j)\) its critical Ising two-point function with all neighbouring exterior spins pinned plus. The planar input is the **discrete, critical, square-lattice FK-Ising** estimate of Duminil-Copin, Hongler and Nolin. In a square of radius \(m\), the probability of connecting its centre to its boundary is at most \(c(1+m)^{-1/8}\), uniformly in \(m\) and the boundary wiring. We use the wired instance, which equals the plus-boundary centre magnetization up to the single lattice spacing in the boundary convention. Spin monotonicity and spin flip then bound the absolute centre mean for any exterior signs. Around \(i,j\) take nonadjacent squares of radii at most one fourth of \(\min(d_i,r),\min(d_j,r)\), where \(r=|i-j|_\infty\). Conditional independence of their interiors and the one-arm bound give
\[
 Q(i,j)^2\le c\big[(1+d_i)^{-1/4}+(1+r)^{-1/4}\big]
                 \big[(1+d_j)^{-1/4}+(1+r)^{-1/4}\big].
\]
At bounded radii use the single-spin bound 1, which also covers \(i=j\). Each boundary distance occurs \(O(n)\) times, and at most \(O(1+r)\) vertices lie at distance \(r\) from a fixed vertex. Thus \(\sum_i(1+d_i)^{-1/4}=O(n^{7/4})\), and the sums in \(j\) of \((1+r)^{-1/4}\), \((1+r)^{-1/2}\) are respectively \(O(n^{7/4}),O(n^{3/2})\). Expanding the product and applying Cauchy–Schwarz gives
\[
 S_n=\sum_{i,j}Q(i,j)^2\le c_0 n^{7/2},\qquad
 T_n=\sum_{i,j}Q(i,j)\le n^2\sqrt{S_n}\le c_1 n^{15/4}.
 \tag{23}
\]
[Duminil-Copin, Hongler and Nolin, published Lemma 5.4 and equation (41)](https://www.ihes.fr/~duminil/publi/RussoSeymourWelsh.pdf#page=25)

A conditional tile can have different prescribed signs \(\xi\) around its boundary. For every spin product \(\sigma_A\),
\(\lvert\langle\sigma_A\rangle_{K,\xi}\rvert\le\langle\sigma_A\rangle_{K_{\rm sq},+}\).
In the Edwards–Sokal representation with all pins plus, each component disjoint from them has weight 2. Changing their prescribed signs conditions that same edge law on the decreasing event that no physical open path joins opposite signs. The event that every unpinned component contains an even number of marks of \(A\) is increasing. Its indicator gives the conditional product for plus pins and bounds the product modulus after averaging over the independent signs of the unpinned components for arbitrary pins. The wired FK law is positively associated. Hence conditioning on the decreasing event can only lower the probability of the parity event. Griffiths' inequality then raises \(K\) to \(K_{\rm sq}\), including any initially missing exterior edges. [Edwards and Sokal, joint spin–bond measure](https://doi.org/10.1103/PhysRevD.38.2009) · [FKG and boundary comparisons for the planar model](https://www.ihes.fr/~duminil/publi/RussoSeymourWelsh.pdf#page=7)

Tie the plus pins to a single ghost spin and randomize its sign. The resulting zero-field model has the same even moments. The pairing bound used in (20) thus applies to these moments with \(Q\), including repeated marks. For conditionally independent tiles with spins \(\sigma,\tau\), put \(V_W=\sum_i\sigma_i\tau_i\) and \(M_W=\sum_i\sigma_i\). The inequality \(e^u\le2\cosh u\) reduces both upper estimates to even moments. At order \(2k\) for \(V_W\), the two moments at the prescribed boundaries are bounded in modulus by the square of the plus pairing sum. Cauchy–Schwarz over the pairings as in (20) bounds the integrated moment by \(((2k-1)!!)^2S_n^k\). One pairing sum for \(M_W\) gives \((2k-1)!!T_n^k\). Therefore for all prescribed exteriors,
\[
 \mathbb E e^{bV_W}\le2(1-b^2 S_n)^{-1/2}\quad(b^2S_n<1),\qquad
 \mathbb E e^{bM_W}\le2e^{b^2T_n/2}.
 \tag{24}
\]
[Duminil-Copin and Tassion, switching Lemma 2.5](https://arxiv.org/pdf/1502.03050#page=12)

In the decoupled reference measure, Cauchy–Schwarz on \(e^{tV+HM}\) gives half the pure log moments at \(2t,2H\). For the former, apply Cauchy–Schwarz again to the even and odd interfaces. The interfaces within each class use disjoint planes. The resulting bound for the original log moment is one fourth the sum of two-plane log moments at \(4t\) over interfaces, plus one half the sum of single-plane field log moments at \(2H\). Tile the first set of planes with sides \(n_t=\lfloor c_t t^{-4/7}\rfloor\) and the second with \(n_H=\lfloor c_H |H|^{-8/15}\rfloor\), omitting a zero source. Choose the constants small enough that \((4t)^2 S_{n_t}\le1/2\) and \((2H)^2 T_{n_H}\le1\). Conditional on the exterior of one tile in the relevant plane or pair of planes, all the other tile factors of that moment are measurable. Iterating (24) bounds each log moment by its number of tiles times \(\log(2\sqrt2)\) or \(\log(2e^{1/2})\), respectively. At fixed couplings take free boxes with horizontal sizes divisible by both relevant side lengths, then increase all three dimensions. The resulting pressure difference is at most \(\log(2\sqrt2)/(4n_t^2)+\log(2e^{1/2})/(2n_H^2)\), which proves (22).

Consequently \(0\le P_a(x,\lambda,y)\le c(\lambda^{8/7}+|y|^{16/15})\) for \(x\le0\) at all sufficiently small meshes on compact parameter sets. First fix \(x=-1\). Convexity in \((\lambda,y)\) bounds slopes on \(0\le\lambda\le L,\ |y|\le Y\) by secants to \(\lambda=L+1\) and to \(y=\pm(Y+1)\). At \(\lambda=0\) the one-sided lower slope is nonnegative by ferromagnetic monotonicity, including negative fields by spin flip. These secants are uniformly bounded by (22), including to the right of \(\lambda_b(-1)\). Theorem 2 gives pointwise convergence on the open side. For each \(\epsilon>0\) small enough, compare the pressure at \(\lambda_b(-1)\) with that at \(\lambda_b(-1)-\epsilon\). Its upper and lower mesh limits differ by at most \(2D_{L,Y}\epsilon\). Letting \(\epsilon\downarrow0\) gives a unique boundary value, and finite nets give compact-uniform convergence through that boundary. The same Lipschitz bounds apply to sequences arriving from larger \(\lambda\). For other \(x<0\) use the exact lattice identity \(P_a(x,\lambda,y)=d^2P_{da}(-1,d^{-7/4}\lambda,d^{-15/8}y)\) with \(d=|x|\). Since \(C_x=d^{-7/4}C_{-1}\), it carries the boundary to \(\lambda_b(-1)\). On compacts in \(\mathcal D\), \(d\) is bounded above and away from zero. This proves the stated joint convergence, relative local Lipschitz continuity, and homogeneity (2). At fixed \(x\) the real limit inherits convexity in \((\lambda,y)\) and spin-flip symmetry.

For each real \(x,\lambda\) in the theorem, Lee–Yang excludes finite-volume field zeros on \(\operatorname{Re}y>0\). Choose the logarithm real on the positive axis. Its real part is bounded by the normalized real pressure at \(\operatorname{Re}y\) by the partition-function triangle inequality. At each fixed mesh, volume-uniform real-axis bounds, Borel–Carathéodory on discs about a positive real centre, and real thermodynamic convergence give a holomorphic pressure on that half-plane. It inherits the same real-part bound. Now (22) bounds the real parts of \(P_{a_n}(x_n,\lambda_n,\cdot)\) on each such disc, uniformly even for sequences approaching the boundary from outside. Its centre values are real, nonnegative and bounded. Borel–Carathéodory gives local boundedness in the complex field. Real-interval convergence and Vitali's theorem then give locally uniform complex-field convergence and a holomorphic limit. Cauchy's formula gives the derivative assertions, and spin flip gives the other half-plane. Applying this argument to arbitrary converging real parameter sequences gives compact uniformity also in \((x,\lambda)\) away from zero field. [Lee and Yang, circle theorem](https://doi.org/10.1103/PhysRev.87.410) · [Fröhlich and Rodriguez, Proposition 7 and Section 4](https://arxiv.org/pdf/1205.6643#page=12)

Finally the background in (1) varies with \(x\). Theorem 2 and field symmetry give \(\Psi(x,0,y)=C_{-1}|x|^{-7/4}y^2/2+o_x(y^2)\). Take \((x,\lambda,y)=(-1,0,\epsilon)\) and \((-3,0,3^{7/4}\epsilon)\). At their midpoint the field is \(m\epsilon\), where \(m=(1+3^{7/4})/2>2^{7/4}\) by strict convexity of \(u^{7/4}\) for positive \(u\). The midpoint pressure minus the average of the two endpoint pressures is
\[
 \tfrac12 C_{-1}m\big(2^{-7/4}m-1\big)\epsilon^2+o(\epsilon^2)>0
\]
for small nonzero \(\epsilon\). This establishes the claimed failure of convexity when temperature is varied jointly with the field.

### Proof of Theorem 2.4

Let \(q_x\) be minus the truncated four-spin function of the disordered continuum plane, so \(q_x=\sum_{\pi}g_x(i-j)g_x(k-l)-S_{4,x}\), where \(\pi\) runs over the three pairings. At four distinct points Aizenman's zero-field current identity gives
\[
 0\le q_x(1,2,3,4)\le2g_x(1-2)g_x(3-4).
\]
In the finite-graph identity the ratio to the indicated product is twice a connection probability in two currents. Taking first the infinite free-plane limit of the inequality and then the separated-point scaling limit gives its continuum form. The two tree integrals used in (A.1f) imply
\[
 \Delta_x:=2C_x^3-D_x=\int g_x(u-v)\,q_x(0,z,u,v)\,d^2z\,d^2u\,d^2v .
 \tag{27}
\]
[Aizenman, Theorem 5.4 and equation (5.13)](https://arxiv.org/pdf/2112.04248#page=19) · [Park, Theorem 1](https://arxiv.org/pdf/2211.13468#page=3)

Choose a bounded physical square \(W\) large enough that \(v=\int_{W^2}g_x(w_1-w_2)\,dw_1dw_2>0\), possible since \(C_x>0\). Set \(k=\int_{W^4}q_x\). For \(T_a=a^{15/8}\sum_{i\in W_a}\sigma_i\), where \(W_a\) is its lattice square, the variance tends to \(v\) and minus the fourth cumulant tends to \(k\). Indeed, disjoint paired two-point factors dominate the scaled fourth moment and its subtracted pairings on these bounded windows. After rounding the marks, each factor has the integrable envelope \(c_W|w_i-w_j|^{-1/4}\), including cells with coincident lattice marks. Dominated convergence and the planar limits then apply.

For a nonnegatively weighted spin sum \(T\) in any finite zero-field Ising graph the Lee–Yang moment generating function factors as \(\exp(by^2)\prod_j(1+y^2/\alpha_j^2)\), with real \(\alpha_j>0\) and \(\sum_j\alpha_j^{-2}<\infty\). Weights zero outside the square are allowed by sending positive exterior fields to zero in the multivariate theorem and using Hurwitz and positivity on the real axis. The inequalities \(0\le u-\log(1+u)\le u^2/2\) for \(u\ge0\) and the coefficients of the logarithm at zero give
\[
 0\le \tfrac12{\rm Var}(T)y^2-\log\mathbb E e^{yT}
      \le(-\kappa_4(T))y^4/24 .
 \tag{28}
\]
Apply (28) to \(T_a\), taking its containing free box to infinity first at fixed \(a\). For \(y>0\), positive association of the field exponentials on translates of \(W_a\) bounds \(\log\mathbb E e^{yT_a}\le a^2|W_a|P_a(x,0,y)\). To see this, tile an increasing square by these translates. Its log moment per site tends to the uniform-field pressure increment at the same coupling, since crossing bonds in the numerator and denominator cost only a surface term at this fixed mesh. Thus (22) and (28) imply \(ky^4/24\ge vy^2/2-c|W|y^{16/15}\) for every fixed \(y>0\), where \(|W|\) is physical area. A sufficiently large fixed \(y\) gives \(k>0\). Now apply Cauchy–Schwarz to \(k=\int_{W^4}q_x\) with the weight \(g_{34}=g_x(w_3-w_4)\). By the current bound \(q_x/g_{34}\le2g_x(w_1-w_2)\), with the ratio set to zero on its zero set. Translating the first mark in (27) gives \(\int_{W^4}g_{34}q_x\le|W|\Delta_x\), so \(k^2\le2|W|^3v\Delta_x\). In particular \(\Delta_x>0\), proving the strict upper bound in Proposition A.1. [Newman, Proposition 2, equations (2.1)–(2.2)](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf#page=2) · [Fröhlich and Rodriguez, multivariate Theorem 1](https://arxiv.org/pdf/1205.6643#page=3)

At \(x=-1\), Proposition A.1 now gives \(C/(1-2\lambda C)-\mathcal X(-1,\lambda)=\Delta_{-1}\lambda^2+o(\lambda^2)\). At a sufficiently small fixed \(\ell>0\), this is positive. With \(X=\mathcal X(-1,\ell)\) we obtain (25). To use it in the lattice, start (16) at the actual coupling \(t=\ell a^{7/4}\). Let \(G_{\ell,a}\) be the infinite-stack free correlation at that coupling. Finite free boxes have their initial matrices bounded entrywise by this kernel. For an increment \(u a^{7/4}\), \(u\ge0\), the positive comparison used for (17) now majorizes the full kernel by
\(\sum_{n\ge0}(ua^{7/4})^nG_{\ell,a}(A G_{\ell,a})^n\), with \(A\) the sum of the two unit vertical shifts. The finite-box comparison applies before the volume limit.

Let \(w_0(z,j)=\exp(\theta_0|az|_\infty+\gamma_0|j|)\), with common positive weights from (17a) and the squared-kernel bound in the proof of (17b) at \(\ell\). Thus \(a^{7/4}\|w_0G_{\ell,a}\|_1\) and \(a^{3/4}\|w_0G_{\ell,a}\|_2\) are uniformly bounded, while \(a^{7/4}\|G_{\ell,a}\|_1\to X\). For \(2uX<1\) choose \(w=w_0^\delta\), with \(0<\delta\le1\) sufficiently small. The inequality \(w_0^\delta-1\le \delta(w_0-1)\) ensures that \(2ue^{\delta\gamma_0}a^{7/4}\|wG_{\ell,a}\|_1\) is uniformly less than 1 at small mesh. Submultiplicativity of \(w\), Young's inequality, and the factors \(e^{\delta\gamma_0}\) from the vertical shifts give, for \(j=1,2\),
\[
 \|wG_{\ell+u,a}\|_j\le
 \frac{\|wG_{\ell,a}\|_j}
      {1-2ue^{\delta\gamma_0}a^{7/4}\|wG_{\ell,a}\|_1}.
 \tag{29}
\]
In particular we have the two uniform weighted norms needed for (17b), including the square norm for the zero-field bond comparison. Choosing one larger interior \(\ell+u\) and decreasing the coupling by Griffiths' inequality makes these bounds common on each compact subset of \([0,L_*)\).

For convergence of each fixed patch at a coupling beyond the old determinant bound, retain the convergence in law from (9) for the uncoupled planar reference. Obtain uniform integrability using (24). In the \(p\)-th moment of the exponential of the patch source, fix \(p>1\), separate field and overlap by Cauchy–Schwarz and split even and odd interfaces. At fixed patch width, height and couplings, cover each horizontal window with a bounded number of tiles of side \(\lfloor c/a\rfloor\). Take \(c>0\) small enough for (23)–(24) at \(4p\lambda a^{7/4}\) and \(2p|y|a^{15/8}\). The same conditional estimates apply to partial tiles by restricting the sums over insertion marks. Iterating over the tiles bounds all these \(p\)-th moments, with constants independent of \(a\). Thus the log moments converge. Equation (17b) gives the pressure limit, and (18) identifies the limiting magnetic susceptibility. The original proofs of (5a), (5b) and differential susceptibility convergence use the weighted mass bound now provided by (29), along with GHS and the Lee–Yang argument away from zero field. The unweighted choice in (29) gives the stated upper bound \(X/[1-2(\lambda-\ell)X]\). The exact mesh substitution with \(d=|x|\) transfers the construction and compact-uniform estimates to \(2\lambda C_x<r_\chi\). At equality, the convex secants from (22) extend the pressure and the nonzero-field derivatives by the proof of Theorem 2.3.

Finally, for each fixed \(\lambda<L_*\) and all sufficiently small \(a>0\), the physical susceptibility \(\chi_f\) is finite at \(K=K_{\rm sq}-a,\ t=\lambda a^{7/4}\). Free-box GHS bounds the uniform-field pressure increment by \(\chi_fH^2/2\), while the tangent in plus-boundary boxes gives a lower bound \(Hm_+\) for \(H>0\). Each finite plus-box zero-field magnetization dominates the infinite plus-state value, and the two boundary pressures agree after taking the volume limit. Letting \(H\downarrow0\) gives \(m_+=0\). Monotonicity in the vertical coupling yields \(t_c(K)\ge\lambda a^{7/4}\). Use \(a^{7/4}\chi_2(K)\to C\) and \(\tanh(\lambda a^{7/4})/a^{7/4}\to\lambda\), then take \(\lambda\uparrow L_*\), proving (26).

## 7. Scope and manuscript record

The scaling path starts at decoupled square critical layers. Equation (15) is a representation by bounded planar observation windows with horizontal and vertical truncation errors. Locating the boundary of spontaneous magnetization in the coupled system, determining the true endpoint of finite scaled susceptibility and its behaviour there, and recovering the all-temperature free energy of the isotropic three-dimensional lattice require further results. In particular, uniform convergence of convex pressures to a cusp does not by itself give a positive zero-field lattice magnetization. The implication can fail even for smooth convex approximants, as \(\sqrt{y^2+\epsilon^2}-\epsilon\to|y|\) illustrates.

The proof is written as a standalone research draft. Its closest historical comparators include the scaling hypothesis and decoupling identities in Section 1. Independent expert review of the mixed-source boundary interpolation and the use of the two planar massive regimes, together with a full comparison with the crossover literature, remains relevant to a journal submission. Theorems 2.3 and 2.4 separate the continuation of the pressure from the stronger estimates needed to continue its curvature at zero field.

The source derivation and its thermal boundary audits remain available for verification. The magnetic-response program checks four finite open stacks, the one-plane cut inequality for 36 endpoint pairs, and finite field variances at three positive fields. Separate programs check 7,380 coarse/fine cluster sign comparisons, the block projection error in two small planes, and 298 differential and 149 finite-increment matrix comparisons. A separate enumeration of the mixed sources checks 15 periodic height inequalities, 2 joint convexity inequalities and 9 cases of the pinned annular factorization and Hölder bound. A fifth verifier checks 108 two-plane overlap moments through order twelve in 18 cases using exact rational arithmetic. A sixth verifier checks 1,068 field and bond inequalities and 418 block overlap counts. These six programs ran successfully on 21 November 2026. A seventh enumerates all \(2^{14}\) configurations of a seven-layer open stack and checks the first four endpoint layers and the quadratic coefficient. An eighth checks 10,000 prescribed-boundary moment comparisons, twelve even source moments and the interface factors on a three-layer stack. A ninth checks the four-point identity, the Lee–Yang fourth-cumulant bound and the restarted finite-matrix comparison. [Quadratic response verifier](verify_stage28_publication_audit.py) · [Independent five-layer enumeration](STAGE28_SECOND_RESPONSE_REVIEW.md) · [Tile and interface verifier](verify_stage29_pressure_boundary.py) · [Fourth-cumulant and restarted comparison verifier](verify_stage30_strict_susceptibility.py)

The proposed full-range construction uses (9)–(15). Theorem 2 uses the disordered-region patch estimate (17b). The susceptibility comparison and its uniform remainder use (16)–(20). [Audit and reproduction commands](AUDIT.md) · [Mixed-source verifier](verify_mixed_sources.py) · [Magnetic-response derivation](../../critical_slab_pressure_20261118/MAGNETIC_RESPONSE.md) · [Initial thermal audit](../../critical_slab_pressure_20261118/THERMAL_CROSSOVER_AUDIT_20261119.md) · [Ordered-side audit](../../critical_slab_pressure_20261118/ONE_SIDED_THERMAL_WINDOW_20261119.md) · [Disordered-side audit](../../critical_slab_pressure_20261118/DISORDERED_THERMAL_WINDOW_20261119.md) · [Spin exploration](../../critical_slab_pressure_20261118/CRITICAL_AMPLITUDE_WINDOW_20261119.md) · [Finite-graph verifier](../../critical_slab_pressure_20261118/verify_magnetic_response.py) · [Projection verifier](../../critical_slab_pressure_20261118/verify_crossover.py) · [Matrix verifier](../../critical_slab_pressure_20261118/verify_susceptibility_continuation.py) · [Further continuation](../../critical_slab_pressure_20261118/SUSCEPTIBILITY_CONTINUATION.md)


## Supplement. Cubic pressure response of ordered square layers at zero field

**Proposition B.** Take \(K_x=K_y=K_{\rm sq}+a\), \(s=\lambda a^{7/4}\), and external field zero. Extend \(P_a(1,\lambda,0)\) evenly to negative \(\lambda\) by flipping alternating layers. Let \(m_a\) denote the spontaneous magnetization of a single infinite plus plane. Let \(c_2(K)\) and \(c_3(K)\) be the coefficients of \(s^2\) and \(|s|^3\) in the one-sided expansion of \(p(K,s,0)\) at fixed \(K=K_{\rm sq}+a\), using the thermodynamic pressure in (1). Set
\[
 B_a=a^{-1/4}m_a^2,\qquad S_a=2a^{3/2}c_2(K),\qquad D_a=a^{13/4}c_3(K).
\]
There are \(a_0,C>0\) and \(0<\lambda_0<1/2\) such that for every \(0<a<a_0,\ 0<|\lambda|<\lambda_0\),
\[
 \left|P_a(1,\lambda,0)-B_a|\lambda|-\tfrac12S_a\lambda^2-D_a|\lambda|^3\right|
 \le C|\lambda|^4(1+\log(1/|\lambda|))^6.                            \tag{B1}
\]
The coefficients converge to \(B=2^{7/8},S_+>0,I_3\), respectively. In particular, after subtracting \(B_a|\lambda|+S_a\lambda^2/2\) at the **same mesh**, division by \(|\lambda|^3\) gives \(I_3\) in the joint limit at any relative speeds. The fixed-\(\lambda\) scaling pressure on this zero-field slice exists. Since \(P_a(x,\lambda,0)=x^2P_{xa}(1,\lambda x^{-7/4},0)\), for each fixed \(x>0\),
\[
 \Psi(x,\lambda,0)= B x^{1/4}|\lambda|+\tfrac12 S_+ x^{-3/2}\lambda^2
       + I_3 x^{-13/4}|\lambda|^3
       +O_x\!\left(|\lambda|^4(1+\log(1/|\lambda|))^6\right)
 \quad(\lambda\to0).                                                   \tag{B2}
\]
This statement concerns the free energy along the square-lattice thermal path at \(y=0\). The ordered regime at nonzero \(y\) remains part of Conditional Theorem 1.

*Coefficient and proof.* Let \(M=2^{7/16}\). Write \(c(u)\) and \(\tau(u,v)\) for the limits of \(a^{-1/4}\langle\sigma_0;\sigma_{[u/a]}\rangle_+\) and \(a^{-3/8}\langle\sigma_0;\sigma_{[u/a]};\sigma_{[v/a]}\rangle_+\), at separated marks, with semicolons denoting connected correlations. Put \(J=\int_{\mathbb R^2}c(u)\,du\). The known quadratic coefficient and the cubic coefficient are
\[
 \begin{split}
 S_+ &= \int_{\mathbb R^2}(c(u)^2+4Bc(u))\,du,\\
 I_3 &= 4M^2J^2+
 \int_{\mathbb R^2\times\mathbb R^2}
 \left[\tfrac43M^3\tau(u,v)+2Mc(u)\tau(u,v)+\tfrac16\tau(u,v)^2\right]\,du\,dv .
 \end{split}                                                           \tag{B3}
\]
The integrals are absolutely convergent. In an ordered plane, GHS and GKS bound its third spin cumulant \(T_{ijk}\) by \(0\le-T_{ijk}\le m_a(C_{ki}+C_{kj})\) for each choice of \(k\), where \(C\) is the connected two-point function. Choosing a spin at distance at least half the triple diameter from both companions gives exponential decay in that diameter at physical distances larger than one. The short-distance bound for the scaled third cumulant is \(C(a+{\rm diam})^{-1/4}\). Park's full-plane positive-boundary theorem covers the three separated marks. Summing the three connected interface placements with multiplicities \(1,6,6\) and applying dominated convergence gives (B3). Cancellation among its terms leaves the sign and nonvanishing of \(I_3\) undetermined. [Full coefficient calculation](../../critical_slab_pressure_20261118/STAGE22_LAYER_RESPONSE_ORDERED_CUBIC.md) · [Planar curvature](../../critical_slab_pressure_20261118/ORDERED_LAYER_CURVATURE_SCALING_20261119.md) · [Park, Theorem 1](https://arxiv.org/pdf/2211.13468#page=3)

To obtain the uniform remainder, bound the bulk excess pressure from above by the six-layer periodic excess pressure using the positive transfer spectrum. Pin only the horizontal exterior of a square of radius \(R\) in the upper comparison, and retain the five interfaces nearest the root inside that square in the lower comparison. Each connected triple of interfaces lifts uniquely from the six-cycle to the infinite stack. On each central unit square a monotone coupling bounds the \(L^2\) difference of the two overlap observables by \(Ce^{-cR}\). This estimate combines the exponential interior magnetization comparison with a dyadic sum of integrable near-diagonal two-point terms. Distant cumulants also contribute \(O(e^{-c'R})\), using the bound on \(T_{ijk}\). Uniform exponential moments of the unit-square overlaps control the integrated Taylor remainder by \(C|\lambda|^4(1+R)^6\). Taking \(R\) proportional to \(1+\log(1/|\lambda|)\) gives (B1) for the pressure with the thermodynamic limit already taken. Equations (B1) and (B3) then give (B2). The two independent finite enumerations verify the interface multiplicities, nonuniform spin cumulants and the six-cycle coefficient at cubic order. [Joint pressure proof, equations (3)–(8)](../../critical_slab_pressure_20261118/STAGE22_LAYER_RESPONSE_JOINT_CUBIC.md) · [Independent audit](../crossover/STAGE22_LAYER_RESPONSE_INDEPENDENT.md) · [First verifier](../../critical_slab_pressure_20261118/verify_stage22_layer_response.py) · [Independent verifier](../crossover/verify_stage22_ordered_layer_cubic.py)

**Corollary B.1 (planar susceptibility criterion for the cubic coefficient).** Under the hypotheses of Proposition B, put \(h=-\tau\), \(H=\iint h\), and \(v_3=MH/J^2\). Then
\[
 -\frac43v_3\ \le\ \frac{I_3}{M^2J^2}\ \le\ 4-\frac43v_3.
                                                                    \tag{B4}
\]
Moreover \(v_3\ge3\) implies \(I_3<0\).

*Proof.* For the three planar marks \(0,u,v\) write \(c_{ij}=c(x_j-x_i)\), \(Q=\iint c_{12}h\), and \(V=\iint h^2\). GHS and GKS give \(0\le h\le M(c_{13}+c_{23})\). Multiplication by \(c_{12}\) and by \(h\), followed by integration, gives \(Q\le2MJ^2\) and \(V\le2MQ\). Here translation and permutation of the marks identify the three integrals of \(c_{ij}h\), and each product of two distinct pair covariances integrates to \(J^2\). Substitution in (B3) proves (B4) and improves its upper endpoint by \(5Q/(3MJ^2)\). At \(v_3=3\), \(H>0\) implies \(V>0\) and hence \(Q>0\). [Compact-window sign test and normalization bounds](STAGE23_CUBIC_SIGN_REDUCTION.md) · [Exact finite checks](verify_stage23_cubic_sign_reduction.py)

*Relation to earlier work.* Harbus, Hankey, Stanley and Chang proposed the scaling weights for interacting Ising planes. Pelissetto and Vicari defined the planar ratio in (B4) as the ordered critical limit of \(-m\chi_{3,+}/\chi_+^2\), with the susceptibilities given by sums of connected correlations. Their low-temperature series analysis gave \(33.011(6)\). They estimated its uncertainty from the spread of extrapolants. A one-sided proof of \(v_3\ge3\) for the square plane remains open in this analysis. [Harbus et al., scaling hypothesis](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.8.2273) · [Pelissetto and Vicari, equations (16)–(17), (22) and footnote 2](https://arxiv.org/pdf/cond-mat/9805317#page=5)
