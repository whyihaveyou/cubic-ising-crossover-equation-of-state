# 无序侧弱耦合压力的水平与竖向边界估计

2026 年 11 月 21 日。沿用主稿式 (1) 的轴距、均匀场和同温度背景。先在固定格距取三维热力学极限。本文只研究 \(x<0,\ \lambda\ge0,\ 2\lambda C_x<1\)。[主稿](PAPER.md) · [二维参数约定](PLANAR_DUAL_IDENTIFICATION_20261121.md) · [端点估计及磁化率识别](JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md) · [逐式独立复核](STAGE19_DISORDERED_WINDOW_INDEPENDENT_REVIEW.md) · [有限窗矩的另一项独立复核](STAGE19_LOCAL_WINDOW_MOMENT_REVIEW.md)

**结论。** 在上述范围内，对每个固定实数 \(y\)，\(P_a(x,\lambda,y)\) 沿全序列收敛。其极限在固定 \(x\) 的容许 \((\lambda,y)\) 域内联合凸，对 \(y\) 为偶函数，并且
\[
 \partial_y^2\Psi(x,\lambda,0)=\lim_{a\downarrow0}a^{7/4}\chi_3(K_a,\lambda a^{7/4}).
\]
该区域内的全序列存在使用独立无限平面的有限支撑倾斜。下文直接给出尺度一致的块误差。对于边界 \(2\lambda C_x=1\)、临界层 \(x=0\) 及有序层 \(x>0\)，证明所用的谱余量或可积尾界仍需另行处理。

## 1. 两个有限窗口

写 \(t=\lambda a^{7/4}, H=|y|a^{15/8}\)，\(B=W\times\{1,\dots,h\}\)，其中 \(W=\{1,\dots,N\}^2,\ N=\lfloor L/a\rfloor,\ L,h\ge1\)，\(h\) 为整数。令 \(S_B=\sum_{u\in B}\sigma_u\)，\(e\) 是向上一步。两个竖键和为
\[
 V_B^\to=\sum_{u\in B}\sigma_u\sigma_{u+e},\qquad
 V_B^\circ=\sum_{u,u+e\in B}\sigma_u\sigma_{u+e}.
\]
前者含顶面连到第 \(h+1\) 层的键。用 \(\mathbb E_0\) 表示独立、无限、无序的二维零场平面。设
\[
 b_{0,a}=\frac{\log\mathbb E_0 e^{tV_B^\to}}{a^2|B|},\qquad
 b_{H,a}=\frac{1}{a^2|B|}\log
 \frac{\mathbb E_0 e^{tV_B^\circ+H S_B}}{\mathbb E_0 e^{tV_B^\circ}}.
\]
对固定 \(x,\lambda\) 有常数 \(D<\infty\)，对所有充分小的 \(a\)、所有 \(L,h\ge1\) 和实数 \(y\)，
\[
 0\le P_a(x,\lambda,y)-b_{0,a}-b_{H,a}
       \le D(\lambda^2+y^2)(L^{-1}+h^{-1}).                         \tag{1}
\]

## 2. 实场部分

记完整三维零场自由关联 \(G(u-v)\)，\(\chi=\sum_vG(v)\)，以及 \(Q_B=|B|^{-1}\sum_{i,j\in B}G(i-j)\)。主稿式 (17a) 给出
\[
 X_a=a^{7/4}\chi=O_{x,\lambda}(1),\qquad
 a^{7/4}(\chi-Q_B)\le D_1(L^{-1}+h^{-1}).                         \tag{2}
\]
以下比较先在大自由盒中进行，所有部分开启的模型的零场二点都由 \(G\) 上界。固定 \(a,B\) 后取自由体积极限。 [指数加权二点与块方差证明，式 (H)、(I)](JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md)

将大盒平铺成 \(B\) 型块，考察完整三维零场态中的局部场对数矩母函数。对两个不同块中的位点 \(i,j\)，其场的混合二阶导数是协方差，FKG 和非均匀场 GHS 将它夹在 \(0\) 与 \(G(i-j)\) 之间。逐块开启场，再以微积分基本定理对先前开启的场积分，每一对不同块出现一次。取每点平均，在固定块形状下使大盒趋于无限，跨块二点和至多为 \((\chi-Q_B)/2\)。这里一切有序跨块对都从一个块内点出发，再除以 2。局部场对数矩母函数的体积密度等于 \(\Delta_Hp=p(K_a,t,H)-p(K_a,t,0)\)，因为切开大盒边界在分子、分母各付出至多边界总耦合。因而
\[
 0\le\Delta_Hp-|B|^{-1}\log\langle e^{H S_B}\rangle_{t,0}^f
       \le\tfrac12 H^2(\chi-Q_B).                                   \tag{3}
\]
[非均匀非负场的 GHS 定理 1.5](https://arxiv.org/pdf/1205.6612#page=3)

现在只在 \(B\) 中施加场。保留全部水平边及 \(V_B^\circ\) 内的竖边，把其余竖边的耦合从 0 插值到 \(t\)。对一条遗漏竖边 \(uv\)，该块场增量的导数为
\[
 0\le \langle\sigma_u\sigma_v\rangle_H-\langle\sigma_u\sigma_v\rangle_0
    \le m_u(H)m_v(H),\qquad m_u(H)\le H\sum_{i\in B}G(u-i).
\]
左端用 GKS，右端先将有场二点拆成协方差与均值乘积，再用 GHS。最后一式是从零场沿非负点场积分。将每条遗漏边分给一个外端 \(u\notin B\)，每个外点至多获分两条竖边。对另一端用 \(m_v(H)\le H\chi\)，并注意 \(\sum_{i\in B,u\notin B}G(u-i)=|B|(\chi-Q_B)\)。积分得到
\[
 0\le |B|^{-1}\log\langle e^{H S_B}\rangle_{t,0}^f-a^2 b_{H,a}
       \le 2t H^2\chi(\chi-Q_B).                                     \tag{4}
\]
在起点只有有限多条竖键，故其场矩母函数正是第 1 节的两项比值。由 (2)–(4)，场的归一误差至多为 \((1/2+2\lambda X_a)y^2D_1(L^{-1}+h^{-1})\)。整体反号涵盖负场。 [Kelly–Sherman 铁磁不等式](https://doi.org/10.1063/1.1664600)

## 3. 零场部分

把锚点属于各块的竖键逐块开启。初始参考是独立无限平面。不同块的两条竖键间的混合二阶导数是零场键协方差。GKS 与 Lebowitz 四点不等式把它夹在 \(0\) 和
\[
 K(r)=G(r)^2+G(r+e)G(r-e)
\]
之间，\(r\) 为两锚点之差。这里用 GKS 将部分开启的二点换成完整 \(G\)。端点重合时四点式仍成立。按 (3) 同样的块间双重积分，每点归一后，零场压力与单块锚点矩母函数之差在 0 和
\[
 \tfrac12 t^2\sum_{r=(z,j)}K(r)\big[1-f_B(r)\big],\qquad
 f_B(r)=\frac{|B\cap(B-r)|}{|B|}
\]
之间。该式尚未除以 \(a^2\)。顶面键按其下端唯一归块，有限大盒最外一层的选取只改动表面量。 [Lebowitz，零场四点不等式](https://www-fourier.ujf-grenoble.fr/~coquilll/files/Lebowitz_GHS74.pdf)

用主稿式 (17) 的卷积级数，并取其中 (17a) 的足够小的 \(\theta,\gamma>0\)。写 \(g_a(z)=e^{\theta|az|_\infty}G_{2,a}(z)\)，二维指数尾给 \(a^{3/2}\|g_a\|_2^2\le C_x'\)。第 \(n\) 项的加权 \(\ell^2(\mathbb Z^3)\) 范数至多为 \((2te^\gamma\|g_a\|_1)^n\|g_a\|_2\)，因为竖向步数分布的 \(\ell^2\) 范数至多为 \(2^n\)，水平卷积用 Young 不等式。几何比严格小于 1 且与小格距有统一余量。因此
\[
 a^{3/2}\sum_r e^{2\theta|az|_\infty+2\gamma|j|}G(r)^2\le C_{x,\lambda}.
\]
用 \(2uv\le u^2+v^2\) 处理移位乘积。有 \(1-f_B(r)\le 2|z|_\infty/N+|j|/h\)，且 \(N\ge L/(2a)\)。乘 \(t^2/a^2=\lambda^2a^{3/2}\)，便给出 (1) 所需的零场误差。这一步使用二维平方可积尾以保留格距幂。 [二维 FK 定理 1.13 与式 (8.6)](https://doi.org/10.1017/fmp.2022.16)

## 4. 两个窗口的极限

固定 \(L,h\)。独立平面的分块磁化联合收敛可用矩法得到。对分离的标记，单层偶矩由 Park 正质量自由分支收敛。把每个格元上的自旋写为 \(\varphi_a=a^{-1/8}\sigma\)，零场配对上界逐项给出 \(\prod_{ij\in\pi} C(1+|u_i-u_j|^{-1/4})\)。每个配对中变量两两分开，该积在有界域可积，重复格点由 \(G_{2,a}(0)=1\) 处理。由此任意有限组分块积分的混合矩收敛。对其任意实线性组合，先以测试函数的绝对值控制偶矩，配对界给至多高斯的阶数增长，故其极限由矩唯一确定。各层独立。 [Park 定理 1](https://arxiv.org/pdf/2211.13468#page=3) · [格距及面自旋识别](PLANAR_DUAL_IDENTIFICATION_20261121.md) · [随机流配对上界的重复标记证明](JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md)

有限网格投影 \(P\) 将 \(D=[0,L]^2\) 上的函数换为分块平均。邻层重叠 \(\int_D\varphi_i\varphi_{i+1}\) 换为 \(\int_D(P\varphi_i)(P\varphi_{i+1})\) 的均方误差为 \(\|(I-P)C_a^{D}(I-P)\|_{\rm HS}^2\)，其中 \(C_a^D\) 为单层二点的积分算子。格元核由上述平方可积包络支配，按二维二点定理在 Hilbert–Schmidt 范数收敛。先固定投影取格距极限，再精细化分割，误差趋零。方窗舍入至 \(N\) 对缩放场和缩放重叠的确定性误差分别为 \(O_{L,h}(a^{7/8})\) 和 \(O_{L,h}(a^{3/4})\)。于是两个窗口所需的线性场与竖边重叠联合依分布收敛。 [CIM 定理 1.1](https://arxiv.org/pdf/2104.12858#page=4) · [主稿投影恒等式 (9)](PAPER.md)

为使指数期望也收敛，取 \(p>1\) 使 \(2p\lambda C_x<1\)。对每个窗口的 \(\mathbb E_0 e^{p(tV+H S)}\) 展开，将各独立平面的偶矩由协方差相同的高斯 Wick 配对和上界，奇矩为零。可取 \(H\ge0\)。令 \(\Gamma_W=(G_{2,a}(u-v))_{u,v\in W}\)，\(A\) 为参与的 \(h\) 或 \(h+1\) 层开边路径的邻接矩阵。标准正态变量上的二次项矩阵 \(T=pt A\otimes\Gamma_W\) 满足 \(\|T\|\le2p\lambda C_a<\rho<1\)，其中 \(C_a=a^{7/4}\chi_2(K_a)\)。同时 \({\rm tr}\,T=0\)，\({\rm tr}\,T^2\le 2h(pt)^2 |W|\sum_zG_{2,a}(z)^2=O_{x,\lambda,p,L,h}(1)\)。线性项系数 \(b\) 满足 \(\|b\|^2\le(pH)^2(h+1)|W|\chi_2(K_a)=O_{x,y,p,L,h}(1)\)。高斯对数矩母函数为
\[
 -\tfrac12\log\det(I-T)+\tfrac12 b^\top(I-T)^{-1}b.
\]
其绝对上界为 \({\rm tr}\,T^2/[4(1-\rho)]+\|b\|^2/[2(1-\rho)]\)。具体地，先按单个标量 \(Z=p(tV+HS)\) 的幂排序。固定阶展开成有限个单项，再逐层使用 Wick 上界。对所得高斯标量 \(Z_G\)，有 \(\mathbb E e^{|Z_G|}\le \mathbb E e^{Z_G}+\mathbb E e^{-Z_G}<\infty\)，因为 \(\|T\|<1\) 对两种符号均成立。因此对标量指数级数求和可以交换积分。这证明两个有限窗口的指数倾斜一致可积。分母由 Jensen 至少为 1。

故 \(b_{0,a}\) 与 \(b_{H,a}\) 在固定 \(L,h\) 各有极限。由 (1) 将 \(P_a\) 的上下极限之差压至任意小，先后次序为固定窗口取 \(a\downarrow0\)，然后取 \(L,h\to\infty\)。实场曲率继而由主稿式 (18) 的 GHS 与块方差推论得到，凸性及偶性从各格距继承。独立有限图枚举通过 1,068 项有理场或键比较，以及 418 项块重叠计数和边界损失比较。可在主目录运行 `python3 -B work/manuscripts/equation_of_state/verify_disordered_patch_comparisons.py`。 [有限复算](verify_disordered_patch_comparisons.py) · [磁化率识别](JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md)

本阶段把尺寸统一性落实在有外部严格二维输入的无序开域。早先较广参数的环带与全正边界论证仍保留原始审阅状态。本结果可作为状态方程稿的独立无序区版本接受同行审读。 [较早的零场环带推导](../../critical_slab_pressure_20261118/DISORDERED_THERMAL_WINDOW_20261119.md) · [较早的磁场与高斯比较](../../critical_slab_pressure_20261118/MAGNETIC_RESPONSE.md)
