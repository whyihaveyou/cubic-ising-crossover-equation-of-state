# Uniform first-order magnetic response of weakly coupled disordered planes

21 November 2026 · Technical proof accompanying Section 6 of the manuscript

The pressure convergence used as a hypothesis in the final part of this note has since been proved throughout the strict disordered region treated there. [Pressure proof](DISORDERED_PATCH_PRESSURE_20261121.md) · [Independent reconstruction](STAGE19_DISORDERED_WINDOW_INDEPENDENT_REVIEW.md)

## The lattice statement

Fix \(x<0\). On \(\mathbb Z^2\times\mathbb Z\), let \(K_a=K_{\rm sq}+xa\), with horizontal axial mesh \(a\), and let \(t_a=\lambda a^{7/4}\) be the coupling on each one of the undirected vertical edges. All couplings are ferromagnetic for sufficiently small \(a\). At each \(a\), take the free zero-field infinite-volume state before forming the susceptibility. Define
\[
 C_a=a^{7/4}\chi_2(K_a),\qquad
 X_a(\lambda)=a^{7/4}\chi_3(K_a,t_a),\qquad
 C_x=\int_{\mathbb R^2}g_x(u)\,du .
\]
Here \(g_x(u)=\lim_{a\downarrow0}a^{-1/4}\langle\sigma_0\sigma_{[u/a]}\rangle_{K_a}\) at distinct scaled points, using the same horizontal axial convention.

**Proposition.** There exist \(a_x,\lambda_x,D_x>0\) such that for all \(0<a<a_x\) and \(0\le\lambda<\lambda_x\),
\[
 \big|X_a(\lambda)-C_a-2\lambda C_a^2\big|\le D_x\lambda^2.                 \tag{A}
\]
In particular, along every pair of positive sequences \(a\to0,\lambda\to0\),
\[
 \frac{X_a(\lambda)-C_a}{\lambda}\ \longrightarrow\ 2C_x^2.               \tag{B}
\]
The planar reference in the difference quotient is \(C_a\) at the same mesh. Replacing it by \(C_x\) requires control of \((C_a-C_x)/\lambda\). The fixed-temperature derivative at decoupling has historical antecedents. The estimate in (A) controls the joint near-critical limit through its uniform remainder. [Liu and Stanley (1973)](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.8.2279)

## The two planar estimates

Write \(G_a(z)=\langle\sigma_0\sigma_z\rangle_{K_a}\), \(z\in\mathbb Z^2\). For this fixed \(x<0\), there are \(b,c>0\), independent of small \(a\), such that for all \(R\ge1\),
\[
 C_a\le b,\qquad
 a^{7/4}\sum_{|az|_\infty>R}G_a(z)\le b e^{-cR},\qquad
 a^{3/2}\sum_z G_a(z)^2\le b.                                          \tag{C}
\]
Indeed \(p_a=1-e^{-2K_a}\) is below \(p_c\) and \(p_c-p_a\asymp_x a\). The FK-Ising characteristic length is comparable to \(a^{-1}\). The upper half of equation (8.6) of Duminil-Copin and Manolescu bounds \(G_a(z)\) by a constant times the square of the critical one-arm probability at \(|z|\wedge L(p_a)\), times \(\exp[-c_0|z|/L(p_a)]\). The one-arm probability is at most a constant times \(r^{-1/8}\) for \(r\ge1\). On scaled cells with \(0<|az|\le1\), the resulting bound for \(a^{-1/4}G_a(z)\) is \(C_x'|az|^{-1/4}\). On \(|az|>1\) it is \(C_x' e^{-c_x'|az|}\). Both this envelope and its square are integrable in two dimensions. The diagonal contributes \(a^{7/4}\) and \(a^{3/2}\) to the respective sums. Summing in square annuli and reducing the exponential rate absorbs the shell multiplicity in (C). The full-plane two-point scaling theorem then gives \(C_a\to C_x>0\) by dominated convergence. [Duminil-Copin and Manolescu, Theorem 1.13 and equation (8.6)](https://doi.org/10.1017/fmp.2022.16) · [Duminil-Copin, Hongler and Nolin, Lemma 5.4](https://www.ihes.fr/~duminil/publi/RussoSeymourWelsh.pdf#page=25) · [Chelkak, Izyurov and Mahfouf, Theorem 1.1](https://arxiv.org/pdf/2104.12858#page=4)

## A finite perturbation of two infinite planes

The upper bound is the geometric-series estimate of Borel, Procacci, Sanchis and Silva for \(d=2,s=1\). Their sufficient condition is \(2\tanh(t_a)\chi_2(K_a)<1\). Since \(\tanh t_a\le t_a\), we may use, uniformly whenever \(2\lambda C_a<1\),
\[
 X_a(\lambda)\le\frac{C_a}{1-2\lambda C_a}.                              \tag{D}
\]
The constant 2 counts the two neighbouring planes. [Borel et al., proof of Theorem 1](https://arxiv.org/pdf/2404.07079#page=11)

Take \(W=\{z: |az|_\infty\le R\}\), \(C_{a,R}=a^{7/4}\sum_{w\in W}G_a(w)\), and let \(\sigma,\tau\) be independent copies of the full zero-field plane. Put
\[
 V_W=\sum_{w\in W}\sigma_w\tau_w,\quad
 M_{a,R}(\lambda)=\mathbb E\exp(\lambda a^{7/4}V_W),\quad
 b_{a,R}=a^{7/2}\sum_{u,v\in W}G_a(u-v)^2\le b'R^2.                     \tag{E}
\]
The last inequality follows from \(|W|\le9R^2/a^2\) for \(a\le1\) and (C). To bound the response in the upper neighbouring layer, keep only vertical edges joining that layer to the source layer over \(W\). By Griffiths' inequality each retained-bond correlation is at most its value in the full stack. The comparison is first made in free boxes. Taking boxes to infinity with \(a,R,\lambda\) fixed gives the tilted measure of two full planes in (E), because only finitely many bonds occur in the tilt. In its unnormalised correlation numerator, expand the ordinary exponential. Every term is a product of nonnegative zero-field spin correlations. The one-bond terms for endpoint \(z\) are \(t_a\sum_{w\in W}G_a(w)G_a(z-w)\). Nonnegative summation over \(z\) gives \(t_a\chi_2\sum_{w\in W}G_a(w)\). Repeat the comparison separately for the lower layer. The source layer contributes at least \(\chi_2\) by deleting all vertical bonds. These are disjoint sets of endpoints. Hence
\[
 X_a(\lambda)\ \ge\ C_a+\frac{2\lambda C_a C_{a,R}}{M_{a,R}(\lambda)}.    \tag{F}
\]
[Kelly and Sherman, ferromagnetic correlation inequalities](https://doi.org/10.1063/1.1664600)

## Repeated marks and the denominator

For \(2k\) labelled sites of one plane, the even spin moment is bounded above by the sum over all pairings of the products of paired two-point functions. To see this for distinct sites in a finite free graph, take independent currents with sources \(A=\{u_1,\ldots,u_{2k}\}\) and \(\varnothing\). The component of \(u_1\) contains another source. Sum the indicators of connection to each other source as an upper bound for 1. Switching the two marks for each indicator gives \(G(u_1,u_i)\langle\sigma_{A\setminus\{u_1,u_i\}}\rangle\) after normalisation. Induction gives the pairing sum. If marks repeat, pair a duplicate with itself, use \(G(u,u)=1\) and \(\sigma_u^2=1\), and include the other nonnegative pairing terms. Taking a free-volume limit preserves the bound. [Duminil-Copin and Tassion, switching Lemma 2.5](https://arxiv.org/pdf/1502.03050#page=12)

Let \(\Pi_{2k}\) be the pairings, \(N_k=(2k-1)!!\), and \(q_\pi(\mathbf w)=\prod_{ij\in\pi}G_a(w_i-w_j)\). Independence gives the square of the planar \(2k\)-spin moment in the two-copy expansion. Cauchy–Schwarz gives \((\sum_\pi q_\pi)^2\le N_k\sum_\pi q_\pi^2\). For each fixed \(\pi\) the sum of \(q_\pi^2\) over \(W^{2k}\) factors into \(k\) copies of \(\sum_{u,v\in W}G_a(u-v)^2\). Thus
\[
 \mathbb E[(a^{7/4}V_W)^{2k}]\le N_k^2 b_{a,R}^k .
\]
Odd moments vanish by flipping one plane. Summing the exponential series and using \(N_k^2/(2k)!=\binom{2k}{k}/4^k\) yields
\[
 1\le M_{a,R}(\lambda)\le (1-\lambda^2 b_{a,R})^{-1/2}
 \qquad(\lambda^2b_{a,R}<1).                                             \tag{G}
\]
The finite replay checks the equality at order two and the bound through order twelve in 18 geometry, coupling and window combinations. It gives 108 exact comparisons. [Finite overlap verifier](verify_overlap_pairing_bound.py)

## Uniform remainder

Restrict to \(0<\lambda<e^{-1}\) and take \(R=\max(1,2c^{-1}\log(1/\lambda))\) with \(c\) from (C). The missing planar mass is at most \(b\lambda^2\). From (E), \(\lambda^2 b_{a,R}=O_x(\lambda^2[1+\log(1/\lambda)]^2)\) uniformly in small \(a\). In particular it is below \(1/2\) after reducing \(\lambda_x\). Since \(1/M_{a,R}\ge\sqrt{1-\lambda^2 b_{a,R}}\ge1-\lambda^2 b_{a,R}\), (F) gives
\[
 X_a(\lambda)\ge C_a+2\lambda C_a^2
       -O_x\!\left(\lambda^3[1+\log(1/\lambda)]^2\right).
\]
Equation (D) gives the complementary error \(4\lambda^2 C_a^3/(1-2\lambda C_a)\). The constants in both estimates depend only on the fixed \(x\). They imply (A), including the decoupled value \(\lambda=0\), and \(C_a\to C_x\) yields (B). All uses of the finite support perturbation precede the choice of the increasing window. No three-variable pressure limit is assumed.

## Endpoint tightness and conditional pressure identification

Fix \(x<0\) and \(0\le\lambda<1/(2C_x)\). The manuscript's finite-graph Lebowitz comparison (16) implies the endpoint convolution bound (17) on passing to the free-volume limit. For clarity, its \(n\)-th term is \(t_a^nN_n(j)\,G_a^{*(n+1)}(z)\), where \(N_n(j)\) counts \(n\) signed unit steps ending at height \(j\). Set \(U_a(\theta)=a^{7/4}\sum_z e^{\theta|az|_\infty}G_a(z)\). By the same envelope as in (C), \(U_a(\theta)\to U_x(\theta)=\int e^{\theta|u|_\infty}g_x(u)\,du\) for small \(\theta\ge0\), and \(U_x(\theta)\to C_x\) as \(\theta\downarrow0\). Choose \(\theta,\gamma>0\) with \(2\lambda e^\gamma U_x(\theta)<1\). The triangle inequality for the horizontal norm, \(|j|\le n\) and \(\sum_jN_n(j)=2^n\) give, uniformly in sufficiently small \(a\),
\[
 a^{7/4}\sum_{z,j}e^{\theta|az|_\infty+\gamma|j|}
    \langle\sigma_{0,0}\sigma_{z,j}\rangle_{K_a,t_a}^{f}
 \le \frac{U_a(\theta)}{1-2\lambda e^\gamma U_a(\theta)}.                \tag{H}
\]
In a horizontal box of side \(N=\lfloor L/a\rfloor\) and height \(h\), the overlap fractions in the variance formula are \((1-|z_i|/N)_+\) and \((1-|j|/h)_+\). One minus their product is bounded above by \(2|z|_\infty/N+|j|/h\). With \(N\ge L/(2a)\), (H) gives, for \(L,h\ge1\) and small \(a\),
\[
  0\le X_a(\lambda)-a^{7/4}\langle S_B^2\rangle/|B|
       \le D_{x,\lambda}(L^{-1}+h^{-1}).                                 \tag{I}
\]
Here \(S_B\) is sampled in the *infinite* free state. Equations (H) and (I) do not assume convergence of the three-variable pressure.

For the identification, suppose that \(P_a(x,\lambda,y)-P_a(x,\lambda,0)\) converges on a real neighbourhood of zero to \(Q(y)\). At finite \(a\), a field \(H\) applied in a large box of the infinite zero-field state has a log moment per site tending to the pressure difference. Conditioning on the exterior changes the finite free log moment by at most twice the strength of bonds crossing the box boundary, by comparing numerator and denominator separately. Tile the large box by copies of \(B\). The expansion of the nonnegative field factors and GKS give a lower bound by the product of the block moments. Each block moment is at least \(1+H^2\langle S_B^2\rangle/2\) by spin flip. For the upper bound, in each finite free box GHS bounds the susceptibility at positive field by its zero-field value, and GKS bounds the latter per site by \(\chi_3\). Integrate the resulting derivative bound twice and take the box limit. This proves both sides of (18) at each mesh. [Griffiths, Hurst and Sherman](https://doi.org/10.1063/1.1665211)

Write \(U=\limsup_{a\to0}X_a\), \(V=\liminf_{a\to0}X_a\). They are finite by (D). Choose \(L,h\) so the right side of (I) is below \(\epsilon\). Let \(a\to0\) along a subsequence attaining \(U\) for the lower bound and \(V\) for the upper bound. Equation (18), with \(H=ya^{15/8}\) and \(a^2|B|\to hL^2\), gives
\[
 (hL^2)^{-1}\log\!\left(1+\tfrac12 y^2 hL^2(U-\epsilon)_+\right)
       \le Q(y)\le \tfrac12y^2 V.
\]
Send \(y\to0\) at fixed \(L,h\), then \(\epsilon\to0\). It follows that \(U=V\) and \(2Q(y)/y^2\to U\). In each finite box the scaled field pressure has second derivative between zero and \(X_a\) at every real field by GHS and spin flip. Hence its derivative is Lipschitz with that bound. The finite-volume and mesh limits inherit the same uniform bound on second differences and are differentiable with locally Lipschitz derivative. Evenness gives \(Q'(0)=0\). Bounding \(Q'(y)\) between chords with endpoints \((1-\delta)y,y,(1+\delta)y\), and then letting \(y\downarrow0\) and \(\delta\downarrow0\), gives \(Q''(0)=U\). Thus convergence of the small-field real pressure increments is the remaining hypothesis for identifying the limit of \(X_a\) at fixed positive \(\lambda\). The full pressure construction at arbitrary \(x,\lambda,y\) requires separate estimates.
