# The scaling pressure at the edge of the susceptibility criterion

On 22 November 2026 this audit examined the three-parameter limit in the magnetic-response manuscript. For fixed \(x<0\) the **pressure** extends to \(2\lambda C_x=1\) for every real \(y\). This adds a two-dimensional boundary in parameter space to the existing open set. At the boundary the limit also controls sequences approaching from the side \(2\lambda C_x>1\). The proof below supplies an independent bound on the physical lattice pressure before passing to any scaling limit. The zero-field curvature still uses the strict margin in the manuscript. [Theorem 2 and the model](PAPER.md) · [Earlier compact-set audit](STAGE21_LIMIT_AUDIT.md)

## Claim and quantifiers

Let \(p\) be dimensionless pressure per spin, defined first by the thermodynamic limit of free rectangular boxes in \(\mathbb Z^2\times\mathbb Z\). Put \(K_a=K_{\rm sq}+xa\), \(t=\lambda a^{7/4}\), \(H=ya^{15/8}\), and
\[
 P_a(x,\lambda,y)=a^{-2}[p(K_a,t,H)-p(K_a,0,0)].
\]
The planar lattice has axial spacing \(a\). Take ferromagnetic \(K_a\), \(\lambda\ge0\). For \(x<0\) let \(C_x>0\) be the scaled susceptibility of the disordered plane as in Proposition A. Write \(\lambda_b(x)=1/(2C_x)\).

*Theorem.* On \(\mathcal D=\{x<0,\ 0\le\lambda\le\lambda_b(x),\ y\in\mathbb R\}\) the real pressures \(P_a\) converge locally uniformly to a finite limit \(\Psi\). In particular, at \(\lambda_b(x)\),
\[
 \Psi(x,\lambda_b(x),y)=\lim_{\lambda\uparrow\lambda_b(x)}\Psi(x,\lambda,y).
 \tag{29.1}
\]
More generally, if \(a_n\downarrow0\) and \((x_n,\lambda_n,y_n)\to(x,\lambda,y)\in\mathcal D\), one may take \(2\lambda_n C_{x_n}>1\) along part or all of the sequence to a boundary point. The pressures tend to the same value. At fixed \(x\) the limit is jointly convex in \((\lambda,y)\), even in \(y\), and locally Lipschitz on the closed strip. It is jointly locally Lipschitz in \((x,\lambda,y)\) on \(\mathcal D\) in its relative topology. For \(d>0\),
\[
 \Psi(x,\lambda,y)=d^2\Psi(x/d,\lambda/d^{7/4},y/d^{15/8}).
 \tag{29.2}
\]
On either open field half-axis, derivatives in \(y\) of any fixed order converge along the same sequences and locally uniformly on \(\mathcal D\) restricted away from zero field. The identification of the curvature at zero field and the expansion in Proposition A.1 have the parameter domains given in the manuscript.

## A bound from finite square tiles

There is an absolute constant \(C\) such that for \(0\le K\le K_{\rm sq}\), all sufficiently small \(|t|,|H|\), and \(t\ge0\),
\[
 0\le p(K,t,H)-p(K,0,0)\le C(t^{8/7}+|H|^{16/15}).
 \tag{29.3}
\]
The proof needs only a one-arm upper bound in one critical square, ferromagnetic comparisons and zero-field moment inequalities. It bypasses the continuum amplitude in the crossover manuscript. The lower bound follows from Jensen in the independent zero-field planes in each finite free box.

**One square.** Let \(W\) be an \(n\times n\) square. Let \(Q(i,j)\) be its critical two-point function with all exterior neighbours pinned plus. For \(i\in W\) write \(d_i\) for its distance in the maximum norm to the exterior. A centred square of radius \(m\) has plus-boundary magnetization at most \(c(1+m)^{-1/8}\) at its centre. This is the Edwards–Sokal identification with the wired connection event and the upper part of the critical square one-arm estimate. Spin monotonicity and spin flip give the same absolute bound for all prescribed exterior spins. The input is a bound uniform in all integer side lengths. [Duminil-Copin, Hongler and Nolin, published Lemma 5.4, equation (41)](https://www.ihes.fr/~duminil/publi/RussoSeymourWelsh.pdf#page=25) · [Edwards and Sokal, spin–bond joint measure](https://doi.org/10.1103/PhysRevD.38.2009)

For \(r=|i-j|_\infty\), use disjoint squares about \(i,j\) of radii at most one fourth of \(\min(d_i,r)\), \(\min(d_j,r)\), respectively. For \(r\) or \(d\) bounded use the bound 1 at that spin. Conditioning on the complement makes the two interior spins independent given their exterior. Thus, with \(A_i=(1+d_i)^{-1/4}\) and \(B_r=(1+r)^{-1/4}\),
\[
 Q(i,j)^2\le c(A_i+B_r)(A_j+B_r).
\]
The diagonal \(i=j\) satisfies this inequality by \(Q(i,i)=1\). Each boundary distance occurs \(O(n)\) times and at distance \(r\) from any site there are \(O(1+r)\) sites. Hence \(\sum_i A_i=O(n^{7/4})\), \(\sup_i\sum_j B_r=O(n^{7/4})\) and \(\sup_i\sum_j B_r^2=O(n^{3/2})\). Expansion of the product and then Cauchy–Schwarz give
\[
 S_n=\sum_{i,j\in W}Q(i,j)^2\le c_0n^{7/2},\qquad
 T_n=\sum_{i,j\in W}Q(i,j)\le n^2\sqrt{S_n}\le c_1 n^{15/4}.
 \tag{29.4}
\]

**Arbitrary prescribed tile exteriors.** For a finite list of interior marks \(A\), an Ising layer at \(K\le K_{\rm sq}\) with fixed signs \(\xi\) on the exterior neighbours satisfies
\[
 |\langle\sigma_A\rangle_{K,\xi}|\le \langle\sigma_A\rangle_{K_{\rm sq},+}.
 \tag{29.5}
\]
Here \(\sigma_A\) denotes the product and repeated equal marks cancel in pairs. To see the effect of the signs, use the spin–bond expansion on actual internal and crossing edges. In the all-plus case the edge weight includes \(2^{k_{\rm int}}\), one factor of two for each component disjoint from the pinned vertices. For arbitrary \(\xi\) the same weight acquires the indicator of the *decreasing* event that no path of actual open edges joins opposite prescribed signs. The all-plus edge measure has the wired random-cluster law and is positively associated. The event that every component disjoint from the pins has even parity for \(A\) is increasing. Under arbitrary signs, the conditional spin-product mean is zero off this event and has absolute value at most one on it. In the all-plus case it is exactly one on the event. Conditioning on the decreasing event and then taking expectations proves the comparison at the same \(K\). Griffiths' inequality takes it up to \(K_{\rm sq}\). At an outer free edge of the finite box, one may start with a zero coupling to a fictitious pin and increase it after the all-plus comparison. [Edwards and Sokal](https://doi.org/10.1103/PhysRevD.38.2009) · [Critical FK-Ising finite-domain FKG and boundary comparisons, Section 2.1](https://www.ihes.fr/~duminil/publi/RussoSeymourWelsh.pdf#page=7) · [Kelly and Sherman](https://doi.org/10.1063/1.1664600)

For an even list of \(2k\) marks, the plus-boundary raw correlation is at most the sum of all products of \(Q\) over pairings. Indeed, tie the pins to one ghost spin and choose its sign fairly. Even spin products are unchanged from the plus law and the augmented graph has zero field. In the product of a current with the marked sources and a sourceless current, the component of the first source must contain another source. Sum the possible partners, use switching and induct on the number of sources. Repeated pairs use \(\sigma_i^2=Q(i,i)=1\). [Duminil-Copin and Tassion, equation (2.2) and switching Lemma 2.5](https://arxiv.org/pdf/1502.03050#page=12)

For two independent layers conditionally on their respective tile exteriors, put \(V_W=\sum_{i\in W}\sigma_i\tau_i\). By \(e^{u}\le2\cosh u\), only even moments are needed for an upper bound. For each list of \(2k\) insertions the product of the two moment moduli is bounded by the square of the pairing sum. Cauchy–Schwarz over its \((2k-1)!!\) terms and summation over the marks give
\[
 \mathbb E e^{bV_W}\le
 2\sum_{k\ge0}\frac{((2k-1)!!)^2}{(2k)!}(b^2 S_n)^k
 =2(1-b^2 S_n)^{-1/2}\quad (b^2 S_n<1).
 \tag{29.6}
\]
For one conditioned layer \(M_W=\sum_{i\in W}\sigma_i\), a single pairing sum gives
\[
 \mathbb E e^{bM_W}\le 2\exp(b^2T_n/2).
 \tag{29.7}
\]
All conditional bounds include exterior signs generated by neighbouring tiles. The factor 2 allows for a nonzero odd moment at fixed boundary.

**Full stack and thermodynamic normalization.** In a finite free rectangular stack, first apply Cauchy–Schwarz to \(e^{tV+HM}\) in the independent planar reference measure, with \(V\) the sum over all vertical bonds and \(M\) the total spin. This bounds the log moment by half the sum of the pure log moments at \(2t\) and \(2H\). For the pure vertical term split interfaces into even and odd heights and apply Cauchy–Schwarz again. Interfaces in either class have disjoint layers. Consequently the vertical part of the original log moment is at most one fourth the sum over interfaces of the two-plane log moments at \(4t\). Each interface occurs once. The field part is at most one half the sum over individual layers of the field log moments at \(2H\).

At \(t>0\) take vertical-comparison tiles of side \(n_t=\lfloor c_t t^{-4/7}\rfloor\), with \(c_t>0\) sufficiently small that \((4t)^2S_{n_t}\le1/2\). At \(H\ne0\) take field-comparison tiles of side \(n_H=\lfloor c_H |H|^{-8/15}\rfloor\), so \((2H)^2T_{n_H}\le1\). Each factor over an entire plane is the product of the tile exponentials. Condition successively on the complement of one tile in its one or two layers. All the other factors still in the product are measurable there. Equations (29.6)–(29.7) bound each conditional expectation by \(2\sqrt2\) or \(2e^{1/2}\), respectively. Use horizontal box dimensions divisible by the two tile sizes and then send all three dimensions to infinity at these fixed couplings. Free boundaries give the target pressure by the usual surface estimate. Division by volume leaves at most
\[
 \frac{\log(2\sqrt2)}{4n_t^2}+
 \frac{\log(2e^{1/2})}{2n_H^2}.
\]
When a coupling vanishes its corresponding summand can be dropped exactly. For small nonzero couplings the integer parts of the chosen side lengths are at least half their arguments. This proves (29.3). In particular all sufficiently fine meshes with \(0\le K_a\le K_{\rm sq}\) obey, on any fixed compact parameter set,
\[
 0\le P_a(x,\lambda,y)\le C\big(\lambda^{8/7}+|y|^{16/15}\big).
 \tag{29.8}
\]
The unscaled exponents give \(t^{8/7}=a^2\lambda^{8/7}\) and \(|H|^{16/15}=a^2|y|^{16/15}\), which is why no mesh constant survives.

## Closing the interval in the coupling

Fix \(x=-1\) first and write \(\lambda_b=\lambda_b(-1)\). As functions of \((\lambda,y)\), thermodynamic pressures at fixed mesh are jointly convex, even in \(y\) and nondecreasing in \(\lambda\ge0\). Convexity comes from the finite-volume log moment with affine parameters. At \(y\ge0\) monotonicity in the ferromagnetic bonds follows from the positive correlation of their endpoint spins, and global spin flip covers negative \(y\). Every rectangle \(0\le\lambda\le L,\ |y|\le Y\) has a mesh-independent Lipschitz bound in both coordinates. To check the left edge, a nonnegative slope in \(\lambda\) is bounded above by the secant to \(\lambda=L+1\). In \(y\) use secants to \(\pm(Y+1)\). The numerators are bounded by (29.8), including in a full neighbourhood to the right of \(\lambda_b\).

The manuscript's Theorem 2 gives the real full-sequence limit for every \(0\le\lambda<\lambda_b\) and \(y\in\mathbb R\). The uniform Lipschitz bound extends the limiting function continuously to the closed rectangle through \(\lambda_b\). At the missing face take any \(\lambda'=\lambda_b-\epsilon\) in the interior. The upper and lower mesh limits at \((\lambda_b,y)\) differ by at most \(2D_{L,Y}\epsilon\). Let \(\epsilon\downarrow0\) to obtain (29.1). A finite net gives uniform convergence on every compact part of the closed strip. The same Lipschitz bound shows convergence for moving points on either side of the face that tend to a point on it. No convergence assumption at any fixed \(\lambda>\lambda_b\) enters. [The strict-region input in the state equation manuscript](PAPER.md) · [Independent derivation of its finite patch comparison](STAGE19_DISORDERED_WINDOW_INDEPENDENT_REVIEW.md)

For \(x<0\) let \(d=|x|\). Direct substitution gives
\[
 P_a(x,\lambda,y)=d^2P_{da}(-1,d^{-7/4}\lambda,d^{-15/8}y),
 \qquad C_x=d^{-7/4}C_{-1}.
\]
Thus the boundary corresponds exactly to the fixed point \(\lambda_b(-1)\) of the normalized temperature slice. On a compact subset of \(\mathcal D\), \(d\) stays bounded above and bounded away from zero. The finite-net conclusion at all sufficiently fine meshes on that slice transfers to compact-uniform convergence and to moving sequences, including those arriving from above. The normalization changes smoothly on such compacts. It also gives joint local Lipschitz continuity of the limit and (29.2). Joint convexity at fixed \(x\) and field symmetry pass directly to the limit.

For nonzero field the Lee–Yang theorem makes each finite-volume log partition function holomorphic on \(\operatorname{Re}y>0\), with the choice of branch real on the positive axis. The triangle inequality for the partition function bounds the real part of the normalized logarithm at \(z\) by its value at \(\operatorname{Re}z\). At fixed mesh trivial real-axis bounds independent of volume suffice to take the thermodynamic limit by Borel–Carathéodory, Montel and real-axis uniqueness. The same real-part inequality then holds for \(P_a\). At all sufficiently small meshes (29.8) bounds the real-axis values uniformly on compact field intervals, even for sequences in \(\lambda\) arriving from the larger side. On discs about a positive real centre of radius less than that centre, Borel–Carathéodory gives uniform bounds on smaller discs, since the real centre value is nonnegative and uniformly bounded. Along any of the sequences in the theorem, convergence on each real interval and the identity theorem identify every holomorphic subsequential limit. Cauchy's formula gives all fixed field derivatives there and negative fields follow by reflection. Compact-uniform convergence for derivatives follows by the same argument along every convergent parameter sequence, including with real \(y_n\to y\ne0\). [Lee and Yang, finite Ising circle theorem](https://doi.org/10.1103/PhysRev.87.410) · [Fröhlich and Rodriguez, Proposition 7 and the boundary discussion in Section 4](https://arxiv.org/pdf/1205.6643#page=12)

## Convexity in the thermal coordinate

There is a strict counterexample to joint convexity in the three real variables. The \(\lambda=0\) section contains the compact segment joining \((-1,0,\epsilon)\) and \((-3,0,3^{7/4}\epsilon)\). Theorem 2 at zero vertical coupling gives \(\Psi(x,0,y)=C_{-1}|x|^{-7/4}y^2/2+o_x(y^2)\). Put \(m=(1+3^{7/4})/2\), strictly larger than \(2^{7/4}\). Substituting at the three fixed temperatures, the midpoint value minus the mean of the two endpoint values is
\[
 \frac{C_{-1}}{2}\,m\big(2^{-7/4}m-1\big)\epsilon^2+o(\epsilon^2)>0
\]
for sufficiently small \(\epsilon\ne0\). This isolates the effect of including the thermal parameter in the convexity inequality. The fixed-\(x\) convexity, compact-uniform pressure convergence in all three coordinates, and holomorphy in the field at fixed **real** \(x,\lambda\) have distinct hypotheses. [Planar curvature and thermal normalization in Theorem 2](PAPER.md)

## What is left open

At \(2\lambda C_x=1\) the geometric expansion for the endpoint mass in (17) of the manuscript loses its strictly positive margin. The new pressure estimate supplies a local Lipschitz constant; it supplies neither summability of the scaled zero-field correlations on that face nor a uniform gap for the Lee–Yang zeros around \(y=0\). Deciding continuity of the zero-field susceptibility from the interior, or whether it remains finite in the scaling limit, requires additional control. The word “boundary” in (29.1) designates the explicitly sufficient criterion. The true phase boundary has a separate definition through magnetization.

At a fixed point with \(x<0,\lambda>\lambda_b(x)\), boundedness and convexity give subsequential compactness but allow different extensions. For example, in the \(x=-1\) normalization the convex functions \(b(a)(\lambda-\lambda_b)_+^{8/7}\), independent of \(y\), vanish on the entire closed strip and satisfy (29.8) with \(0\le b(a)\le2\). Choosing \(b(a)=1+\tfrac12\sin(\log(1/a))\) makes their exterior limits depend on the sequence. Defining them at other \(x<0\) by the same exact mesh substitution preserves the lattice rescaling identity. This establishes the logical limitation of these particular pressure estimates. The functions in the example are mathematical tests of the inference.

At \(x=0\) equation (29.8) still bounds the family. In particular if \(x_n\le0\) and \((\lambda_n,y_n)\to(0,0)\), then \(P_{a_n}\to0\) for every \(0\le K_{a_n}\le K_{\rm sq}\). The pointwise \(8/7\) amplitude for \(x=0,\ y=0\) belongs to the crossover manuscript. The simultaneous mixed pressure at general \(x=0,\lambda>0,y\ne0\) and at general ordered \(x>0\) would require independent control of the pressure's horizontal boundary loss, with a normalization uniform in area and number of layers. Conditional Theorem 1 in the manuscript explicitly assumes these estimates. Proposition A.1 describes fixed negative \(x\) and \(\lambda\downarrow0\). It gives no zero-field curvature bound on the added face. [Critical-plane zero-field theorem](../crossover/PAPER.md) · [Statement of the conditional construction and Proposition A.1](PAPER.md)

The next concrete test is an improvement of the endpoint-preserving susceptibility comparison at \(2\lambda C_x=1\). It must replace the divergent row-sum geometric series by a bound uniform in the mesh or give direct estimates on field increments satisfying \(o(|y|)\) at zero. This audit establishes the pressure extension and the nonzero-field response. Its priority relative to the historical decoupling literature and external peer review remain to be established.

## Finite check and recovery

The exact-rational verifier enumerates all 625 distinct exterior-field profiles of a two-by-two tile, including missing exterior bonds, and its 16 spin monomials. It checks 10,000 signed-to-plus inequalities, six even moments for the one-layer source, and six for the two-layer overlap. On all 4,096 configurations of a three-layer tile it checks the separate powers of 2 and 4 from the two Cauchy–Schwarz inequalities. The thermodynamic and mesh passages are proved above. [Verifier](verify_stage29_pressure_boundary.py) · [Replay output](STAGE29_PRESSURE_BOUNDARY_REPLAY.log)

Run from the project root.

~~~sh
python3 -B work/manuscripts/equation_of_state/verify_stage29_pressure_boundary.py
~~~

## Manuscript integration

Theorem 2.3 appears in Section 1 and its proof in Section 6. Equations (22)–(24) give the pressure bound, the planar tile estimates and the conditional source bounds. The complex-field paragraph gives the real-part bound, the two uses of normal families and the uniqueness conclusion by Vitali's theorem. An explicit strict midpoint violation follows in the next paragraph. The previous manuscript, with Proposition A.1 and its proof of \(D_x>0\), was archived before this integration with its original byte hash and modification time. [Current manuscript](PAPER.md) · [Archive before Theorem 2.3](archive/20261122_before_stage29_closed_pressure_domain/PAPER.md)

The archival SHA-256 is 82c3f51b91594ccd5056c32b87a290fc47bde4d80a388c3e26f63885cbbbf020, with modification time 1795322342660123645 ns since the Unix epoch. The integrated manuscript SHA-256 is b83f08d47aad2e539db5ef5bf33a91fcbe40193a2c6b71e0da5501d82b16a36a. The new theorem, proof, holomorphy argument and midpoint test begin on lines 119, 452, 491 and 493, respectively. All 36 earlier display labels and their order pass comparison against the archive. The six manuscript-directory verification programs pass after integration.

The independent project referee reviewed this exact manuscript hash, including the published one-arm hypothesis, the distinction between physical connections and artificial wiring, both Cauchy–Schwarz constants, the closure and complex-field limits, and the strict midpoint inequality. [Independent review](STAGE29_PRESSURE_BOUNDARY_INDEPENDENT.md)
