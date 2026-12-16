# The cubic pressure response and the planar three-point susceptibility

22 November 2026. We examine Proposition B on the ordered square-lattice path \(K=K_{\rm sq}+a\), \(a\downarrow0\), with zero external field. The ordinate \(I_3\) is the coefficient of \(|\lambda|^3\) in the thermodynamic pressure after the same-mesh subtraction in (B1). The following two-sided estimate reduces a sufficient test for its strict negativity to a single nonnegative integral of the two-dimensional plus state. It also gives an elementary, outward bound on the scale of the required integral. [Proposition B and formula (B3)](PAPER.md#supplement-cubic-pressure-response-of-ordered-square-layers-at-zero-field)

## 1. Two-sided bound and its equality case

Use the axial mesh and the normalization of (B3). Let \(M=2^{7/16}\), \(c_{ij}=c(x_j-x_i)\ge0\), \(h_{123}=-\tau(x_2-x_1,x_3-x_1)\), and \(J=\int_{\mathbb R^2}c>0\). With \(x_1=0,x_2=u,x_3=v\), write
\[
 H=\iint h_{123},\qquad Q=\iint c_{12}h_{123},\qquad V=\iint h_{123}^2,
 \qquad v_3=\frac{MH}{J^2}.
\]
Each double integral is over \(du\,dv\). Then
\[
 \boxed{\displaystyle
 -\frac43 v_3\ \le\ \frac{I_3}{M^2J^2}\ \le\
 4-\frac43v_3-\frac{5Q}{3MJ^2}\ \le\ 4-\frac43v_3 .}              \tag{1}
\]
In particular \(v_3\ge3\) implies \(I_3<0\), including equality in the hypothesis.

Indeed, nonuniform GHS and the second Griffiths inequality in the ordered plus state give \(0\le h_{123}\le M(c_{13}+c_{23})\) as well as its two permutations. Translation invariance and a change of integration variables with Jacobian of absolute value one give \(\iint c_{12}h_{123}=\iint c_{13}h_{123}=\iint c_{23}h_{123}\). They also give \(\iint c_{12}c_{13}=\iint c_{12}c_{23}=J^2\). Multiplying the pointwise bound by \(c_{12}\) and by \(h_{123}\) thus gives \(Q\le2MJ^2\) and \(V\le2MQ\). Insert these in
\[
 I_3=4M^2J^2-\tfrac43 M^3 H-2M Q+V/6.
\]
The lower bound uses \(V\ge0\). The upper bound retains the negative amount \(-5MQ/3\). When \(v_3=3\), \(H>0\), hence \(V>0\) and \(Q>0\). These calculations already apply with sums on a translation-invariant lattice in a positive phase with summable correlations, upon replacing \(I_3,M,J\) by \(c_3(K),m,\chi\). No field derivative of the infinite pressure or continuum joint law is needed here. [Three-interface identity and connected-moment bounds](../../critical_slab_pressure_20261118/STAGE22_LAYER_RESPONSE_ORDERED_CUBIC.md) · [Lebowitz, finite-graph correlation inequalities](https://www-fourier.ujf-grenoble.fr/~coquilll/files/Lebowitz_GHS74.pdf)

## 2. Matching \(v_3\) to the planar literature

At fixed \(K>K_{\rm sq}\), let \(\chi_{3,+}(K)=\sum_{u,v\in\mathbb Z^2}\langle\sigma_0;\sigma_u;\sigma_v\rangle_+\) and \(\chi_+(K)=\sum_{u\in\mathbb Z^2}\langle\sigma_0;\sigma_u\rangle_+\). Three independently scaled quantities enter the ratio:
\[
 a^{-1/8}m\to M,\qquad a^{7/4}\chi_+(K)\to J,\qquad
 -a^{29/8}\chi_{3,+}(K)\to H .
\]
The powers cancel in \(-m\chi_{3,+}/\chi_+^2\). This identifies \(v_3\) directly as the limit of the connected, zero-momentum ratio used in the two-dimensional low-temperature literature. An overall spin normalization and a common change of length unit also cancel in that dimensionless ratio.

For this passage, Park's Theorem 1 supplies correlations for two or three *separated* marks on the massive plus branch \(m_{\rm P}<0\). The square thermal path has axial mesh \(a\), rhombus mesh \(a/\sqrt2\) and limiting Park parameter \(-2\). To handle the \(O(a^2)\) deviation of the elliptic nome, squeeze the uncentered correlations in the coupling between fixed masses \(-2\pm\epsilon\), using GKS in finite plus domains before the whole-plane limit. Dilation and smoothness of the separated-point functions yield continuity in the mass inside the ordered branch. Subtract the products of means and two-point functions only after this squeeze. For a triple of scaled diameter \(d\), one vertex is at distance at least \(d/2\) from both others. The pointwise GHS/GKS bound and the mesh-uniform connected bulk two-point upper bound give a majorant \(C d^{-1/4}\) near the joint diagonal and \(C e^{-c d}\) for \(d\ge2\), after enlarging constants over lattice cells. Both this majorant and its square are integrable in four dimensions. In \(c_{12}h_{123}\) the extra \(|u|^{-1/4}\) near \(u=0\) is locally integrable, and half the diameter exponential suffices at infinity. These facts justify the changes of anchors and limit exchanges in (1), including repeated discrete sites. They also separate the two-dimensional cumulant input from the uniform thermodynamic-pressure remainder in (B1). [Park, Theorem 1 and Corollary 2](https://arxiv.org/pdf/2211.13468#page=3) · [Planar two-point bounds (2)–(5)](../../critical_slab_pressure_20261118/ORDERED_LAYER_CURVATURE_SCALING_20261119.md) · [Proof of the mesh-uniform remainder](../../critical_slab_pressure_20261118/STAGE22_LAYER_RESPONSE_JOINT_CUBIC.md)

Pelissetto and Vicari define this very ratio in (16)–(17) and report \(v_3=33.011(6)\) in (22). Their Section III extrapolates a square-lattice low-temperature series through order 23. Their quoted uncertainty combines the dispersion of accepted Padé, Dlog-Padé and integral approximants. It gives a numerical reason to test the negative sign. It supplies no one-sided rigorous enclosure for \(v_3\). Substituting \(33.011\) as an illustration places the two outer endpoints of (1) at about \(-44.015\) and \(-40.015\), in units of \(M^2J^2\). The unconditional mathematical statement is (1). [Pelissetto and Vicari, equations (16), (17), (22) and footnote 2](https://arxiv.org/pdf/cond-mat/9805317#page=5)

## 3. A compact-window sufficient test with rational threshold

In the axial convention of Proposition B one has
\[
 \frac{1}{96\pi}\le\frac{J}{M^2}
 \le\frac{1}{96\pi}+\frac{1}{48\pi^3}
       +\frac{729}{51840\pi^5[1-(e/(2\pi))^2]}
 <\frac{81}{20000}.                                                \tag{2}
\]
Consequently, a certified computation on **any** bounded set \(D\) of separated marks that gives
\[
       \frac{1}{M^3}\iint_D h_{123}\,du\,dv
                 \ \ge\ 3(81/20000)^2
                 \ =\ \frac{19683}{400000000}                       \tag{3}
\]
proves \(I_3<0\). The mass convention in (2) and the four-dimensional integration measure in (3) matter. Since \(h_{123}\ge0\), no numerical upper bound on the omitted three-point tail is needed for this test.

To prove (2), use the positive even-particle row expansion for the ordered plane. Write \(J_n\) for the contribution to \(J/M^2\) with \(n=2,4,\ldots\). Rotational invariance and integration of \(2\pi r\,dr\) in axial mass 4 give
\[
 J_n=\frac{\pi}{8n!(2\pi)^n}
 \int_{\mathbb R^n}
 \frac{\prod_{i<j}\tanh^2((\theta_i-\theta_j)/2)}
      {(\sum_i\cosh\theta_i)^2}\,d^n\theta.                         \tag{4}
\]
For completeness, take a fixed positive axial distance \(r\) and lattice momenta \(q_i=ap_i\) in the exact row formula. Then \(\gamma(ap_i)/a\to\sqrt{16+p_i^2}\). The product factors are bounded in absolute value by one, and each one-particle integration has the integrable envelope \(C_r e^{-c_r\sqrt{1+p^2}}/\sqrt{1+p^2}\). Its \(n\)th power divided by \(n!\) is summable in the particle number after integration. The rapidity substitution \(p_i=4\sinh\theta_i\) gives the displayed hyperbolic pair factors and individual exponential factors \(e^{-4r\cosh\theta_i}\). Tonelli's theorem then allows radial integration and summation because the terms are nonnegative. [Palmer–Tracy, Theorem 5.0](https://www.math.ucdavis.edu/~tracy/selectedPapers/1980s/CV18.pdf#page=46) · [Lisovyy, plane formula (2.1)–(2.4)](https://arxiv.org/pdf/hep-th/0108015#page=3)

The substitutions \(z=(\theta_1+\theta_2)/2,\ w=(\theta_1-\theta_2)/2\) give \(J_2=1/(96\pi)\). For \(n\ge4\), bound the numerator by one and \((\sum\cosh\theta_i)^{-2}\) by \(n^{-2}\prod(\cosh\theta_i)^{-2/n}\). Since \(\cosh\theta\ge e^{|\theta|}/2\), each integral is at most \(n\,2^{2/n}\). Hence \(J_n\le(\pi/2)d_n\), where \(d_n=(n/(2\pi))^n/(n^2 n!)\). The ratio \(d_{n+1}/d_n=(1+1/n)^n(n/(n+1))^2/(2\pi)\) is below \(e/(2\pi)\). Keep the \(n=4\) bound and sum from \(n=6\) with that squared geometric ratio. The stated rational upper bound follows already from \(\pi>157/50,\ e<68/25\). Applying (1) proves (3). [Original two-particle normalization calculation](../../critical_slab_pressure_20261118/ORDERED_LAYER_CURVATURE_SCALING_20261119.md)

## 4. Checking the coefficient directly in pressures

For \(0<3t<\lambda_0\) let \(P_a(t)=P_a(1,t,0)\). The third forward difference
\[
 \mathcal D_a(t)=\frac{P_a(3t)-3P_a(2t)+3P_a(t)-P_a(0)}{6t^3}
\]
obeys \(|\mathcal D_a(t)-D_a|\le C' t(1+\log(1/t))^6\) uniformly in small \(a\). Indeed the finite difference annihilates the same-mesh polynomial terms of degrees 0, 1 and 2 and evaluates the cubic term to \(6D_at^3\). The errors at the three nonzero arguments in (B1) give \(C'\le22C\), since \((3^4+3\cdot2^4+3)/6=22\). Thus \(\mathcal D_a(t)\to I_3\) at every relative speed as \(a,t\downarrow0\), without supplying either \(B_a\) or \(S_a\) numerically. Rigorous pressure errors in the numerator must be \(o(t^3)\) to recover the limit from inexact input. This is a positive-half-axis forward difference at the cusp.

## 5. Manuscript scope and outstanding test

Equations (1)–(3) can accompany Proposition B after (B3). The real pressure, constrained ordered thermal path, same-mesh cubic limit and the susceptibility-ratio bounds admit proofs in the independent state-equation draft. A proof of the sign now needs only a one-sided lower bound on a finite continuum integral, or an independent rigorous \(v_3\ge3\). The cited numerical work does not supply either. The general ordered parameter region with a magnetic field and the isotropic three-dimensional bulk pressure remain open. The replay below checks the lattice bounds for 16 exact finite examples, the scalar outward constant in (2) and the finite-difference weights. [Exact verifier](verify_stage23_cubic_sign_reduction.py)
