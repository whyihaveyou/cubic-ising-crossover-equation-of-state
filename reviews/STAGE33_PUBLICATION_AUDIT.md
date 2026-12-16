# 阶段 33　弱耦合方形 Ising 层的一个显式磁化率余量

2026 年 11 月 22 日。审查对象为 [PAPER.md](PAPER.md) 的定理 2.4，原稿 SHA-256 为 `be2c051e2153bb9a3150c9cd644e67c1c49da9ed52c1f42e76e44599e26b6835`。

**可附入论文的推论。** 采用原稿的轴向格距和每条无向键计一次的约定。对每个 \(x<0\)，在
\[
              0\le 2\lambda C_x\le 1+10^{-67}
\]
上，缩放压力及其前两阶实磁场导数在紧集上一致收敛，零场曲率等于自由态的缩放磁化率。此外，
\[
 \liminf_{K\uparrow K_{\rm sq}}2\chi_2(K)\tanh t_c(K)\ \ge\ 1+10^{-67}.
 \tag{S1}
\]
下文给出的未取整余量大于 \(6.25\,10^{-67}\)，故显示区间的右端也在曲率证明的开域内。这个常数给出严格充分条件，实际临界曲线的振幅仍待确定。原稿的定理 2.4 给了依赖三维磁化率 \(\mathcal X(-1,\ell)\) 的隐式余量。本审查给出一个只用二维输入的数值下界。[原定理和符号](PAPER.md#proof-of-theorem-24) · [阶段 30 的证明](STAGE30_STRICT_SUSCEPTIBILITY_EXTENSION.md)

## 一、方窗中损失的磁化率可以保留到整个堆叠模型

先固定 \(x=-1\)、轴距 \(a>0\)、\(s=a^{7/4}\)。在零场自由有限盒内，记 \(G_0\) 为解耦平面的两点矩阵，\(A_P\) 为任一组选定竖键的两个有向邻接项，\(A_O\) 为其余竖键的邻接矩阵。记 \(G_P\) 为只在 \(P\) 上打开耦合 \(t=\ell s\) 后的真实两点矩阵，\(G_{\rm all}\) 为全部打开后的矩阵。对非负矩阵 \(B,H\) 定义
\[
 \Phi_B(H)=\sum_{n\ge0} H(BH)^n,\quad
 R_P=\Phi_{tA_P}(G_0),\qquad R_{\rm all}=\Phi_{t(A_P+A_O)}(G_0).
\]
当 \(2t\chi_2<1\) 时，最后一个级数有有限的最大行和。先加入 \(P\)，然后从真实的 \(G_P\) 开始加入 \(O\)。原稿式 (16) 的有限图微分比较分别给
\(G_P\le R_P\)、\(G_{\rm all}\le\Phi_{tA_O}(G_P)\)。按每条路径中属于 \(O\) 的各步分段，正项恰好重新组成
\(\Phi_{tA_O}(R_P)=R_{\rm all}\)。每项都可逐元素比较，零次项为 \(R_P-G_P\)，因而
\[
               R_{\rm all}-G_{\rm all}\ \ge\ R_P-G_P\ \ge 0 .
 \tag{S2}
\]
这一步对平面内所有键保持原耦合，对 \(P\) 的边界形状没有要求。在固定格距上取自由盒极限，真正的两点函数由 GKS 收敛，正项级数由单层总质量控制。于是 (S2) 对无限体、有限个打开的竖键也成立。[原稿式 (16)–(17)](PAPER.md#6-the-disordered-region-pressure-and-its-zero-field-curvature) · [Lebowitz 的四点不等式](https://www-fourier.ujf-grenoble.fr/~coquilll/files/Lebowitz_GHS74.pdf)

取 \(P\) 为第 0、1 两层在方窗 \(W_a\) 上的同址竖键。记 \(W\) 为其极限物理方窗。对第 0 层的起点 \(i\in W_a\) 平均，只保留同层终点 \(j\in W_a\)。左边的未截断无限体行和平移不变，故若 \(C_a=s\chi_2,\ X_a(\ell)=s\chi_3(K_{\rm sq}-a,\ell s)\)，则
\[
 \frac{C_a}{1-2\ell C_a}-X_a(\ell)
 \ \ge\ \frac{V_{R,a}(\ell)-V_{I,a}(\ell)}{a^2|W_a|},\qquad
 V_{R,a}=a^{15/4}\!\sum_{i,j\in W_a}(R_P)_{i0,j0},
 \quad V_{I,a}=a^{15/4}\!\sum_{i,j\in W_a}(G_P)_{i0,j0}.
 \tag{S3}
\]
归一化来自 \(a^{7/4}/|W_a|=a^{15/4}/(a^2|W_a|)\)。三个方向的热力学极限先于格距极限。这个估计允许只在一个固定窗内计算正的损失，在其余空间保留原几何级数上界。

## 二、只含单平面积分的误差常数

以下先在原稿的物理单位中计算。令 \(T_a=s(G_{2,a}(i-j))_{i,j\in W_a}\)，内积为 \(a^2\sum_i\)。这是半正定矩阵，\(\|T_a\|\le C_a\)。对两张独立无序平面的自旋 \(\sigma,\tau\)，定义
\[
 F=a^{15/8}\sum_{i\in W_a}\sigma_i,\quad I=s\sum_{u\in W_a}\sigma_u\tau_u,\quad
 N(\ell)=\mathbb E[F^2e^{\ell I}],\quad Z(\ell)=\mathbb E[e^{\ell I}].
\]
于是 \(V_{I,a}=N/Z\)，由两层交替的竖向路径得
\(V_{R,a}=\langle{\bf1},T_a(1-\ell^2T_a^2)^{-1}{\bf1}\rangle\)。置
\(v_a=\mathbb E F^2,\ h_a=\mathrm{tr}(T_a^2)\)。 \(N,Z\) 的奇次系数因翻转 \(\tau\) 而消失，偶次系数非负。记 \(N_2=\mathbb E[F^2I^2]/2,\ Z_2=\mathbb E[I^2]/2\)，则 GKS 给 \(N_2-v_aZ_2\ge0\)。对 \(0\le\ell\le\rho<1/C_a\)，用 \(Z(\ell)\ge1+\ell^2 Z_2\) 以及 \(N\) 的非负系数，得
\[
 V_{I,a}(\ell)\le v_a+\ell^2(N_2-v_aZ_2)+(\ell/\rho)^4 N(\rho).
 \tag{S4}
\]
在 \(N(\rho)\) 的每个单项式中，对两张独立平面分别用 Wick 配对不等式，以同协方差的独立高斯平面从上控制。这也覆盖重合的格点。高斯双线性指数的行列式和第 0 层倾斜后的协方差给
\[
 N(\rho)\le
 \det(1-\rho^2T_a^2)^{-1/2}
 \langle{\bf1},T_a(1-\rho^2T_a^2)^{-1}{\bf1}\rangle
 \le \frac{v_a}{1-\rho^2 C_a^2}
       \exp\!\left(\frac{\rho^2 h_a}{2(1-\rho^2 C_a^2)}\right).
 \tag{S5}
\]
最后一项只用 \(T_a\) 的非负谱、\(-\log(1-b)\le b/(1-b)\) 以及 \(h_a=\sum \mathrm{eig}(T_a)^2\)。[两点配对的原稿推导](PAPER.md#identification-of-the-field-curvature) · [随机流切换引理](https://arxiv.org/pdf/1502.03050#page=12)

令 \(g=g_{-1}\)，\(q_4(i,j,u,v)=\sum_{\rm pairings}g_{12}g_{34}-S_4(i,j,u,v)\)。定义
\[
 v=\int_{W^2}g(i-j),\qquad h=\int_{W^2}g(i-j)^2,\qquad
 \omega=\int_{W^4}g(u-v')q_4(i,j,u,v')\,di\,dj\,du\,dv'.
\]
每个平面坐标均用二维面积元。有限格距的 \(\omega_a\) 是 \(\sum_{i,j,u,v'}G_{uv'}(-U_{4,a})(i,j,u,v')\) 乘 \(a^{29/4}\)。\(V_{R,a}\) 的二次系数为 \(\langle{\bf1},T_a^3{\bf1}\rangle\)。减去 \(N_2-v_aZ_2\) 后，交换 \(u,v'\) 合并两种交叉配对，正好得到 \(\omega_a/2\)。每个高阶路径项非负。固定方窗时 \(v_a\to v,\ h_a\to h,\ \omega_a\to\omega\)。在重合格元上，随机流界 \(-U_{4,a}\le 2G_{iu}G_{jv'}\) 给出由三条两点线组成的树；其三个独立位移上的 \(|w|^{-1/4}\) 奇性可积。分离点的极限取 Park 的自由全平面支。[Park，定理 1](https://arxiv.org/pdf/2211.13468#page=3) · [Aizenman，定理 5.4、式 (5.13)](https://arxiv.org/pdf/2112.04248#page=19)

写 \(C=\int_{\mathbb R^2}g\) 及 \(B=C/(1-2\ell C)\)。结合 (S3)–(S5)，只要 \(2\ell C<1\) 且 \(\rho C<1\)，有
\[
 B-\mathcal X(-1,\ell)\ \ge\
 \frac1{|W|}\!\left\{\frac{\ell^2\omega}{2}
       -(\ell/\rho)^4\,\frac{v}{1-\rho^2 C^2}
         \exp\!\left(\frac{\rho^2 h}{2(1-\rho^2 C^2)}\right)\right\}.
 \tag{S6}
\]
原稿定理 2 在此处的旧严格区间内已给 \(X_a(\ell)\to\mathcal X(-1,\ell)\)。即使只需要右端的显式估计，也可直接对非负的 \(\omega_a\) 在下面四个分离小方块上用 Fatou 引理、GKS 与临界四点上界。

## 三、平面归一化与数值下界

以 \(H(r)=\tau_+(r,1/\pi)\) 表示无序全平面的 Wu–McCoy–Tracy–Barouch 缩放两点函数。对原稿 \(x=-1\) 的物理轴距，\(g_{\rm ax}(w)=A\,H(\mu|w|)\)，其中 \(A=2^{7/8},\ \mu=4\)。在 Park 的菱形格距 \(\delta=a/\sqrt 2\)、质量绝对值 2 下，轴距归一额外乘 \(2^{-1/8}\)，其式中的贝塞尔函数自变量为 \(2|m|\,|w|\)。在无量纲坐标 \(w'=\mu w\) 分别将两点、四点函数除以 \(A,A^2\)。于是
\[
 C_{\rm ax}=A\mu^{-2}C,\quad
 \ell_{\rm ax}=\mu^2\ell/A,\quad \rho_{\rm ax}=\mu^2\rho/A,\quad
 v_{\rm ax}=A\mu^{-4}v,\quad h_{\rm ax}=A^2\mu^{-4}h,\quad
 \omega_{\rm ax}=A^3\mu^{-8}\omega.
\]
由此 (S6) 两边包括 \(\mathcal X\) 都只多因子 \(A\mu^{-2}\)，且 \(2\ell_{\rm ax}C_{\rm ax}=2\ell C\)。以下积分和小耦合都用 \(H\) 的无量纲单位。温度、场和耦合返回原稿单位时，(S1) 的常数原样保留。[WMTB，二维缩放区精确结果](https://doi.org/10.1103/PhysRevB.13.316) · [Park，推论 3](https://arxiv.org/pdf/2211.13468#page=3) · [Bothner，定理 1.1、1.2 与临界归一](https://arxiv.org/pdf/1710.04295#page=2)

无序支的形状因子展开为正的奇粒子项之和。这里只需要其中的一粒子项和能量下界。在晶格上取轴向分离 \(R\)，写 \(b=\sinh(2K)\)、\(\cosh\epsilon(p)=b+b^{-1}-\cos p\)。Lisovyy 式 (2.2)–(2.4) 的每项在横向动量相位为零时均非负，且每个粒子的能量至少为 \(\epsilon_0=\epsilon(0)\)。于是距离增加 \(L\) 时所有项都至多乘 \(e^{-L\epsilon_0}\)。整个展开的公因子是 \(\xi=|1-b^{-4}|^{1/4}\)，一粒子项除掉 \(\xi\) 后恰为 \((2\pi)^{-1}\int_{-\pi}^{\pi}e^{-R\epsilon(p)}dp/\sinh\epsilon(p)\)。由 \(b=1-2\sqrt2\,a+O(a^2)\) 可直接验得 \(\epsilon_0/a\to4,\ \xi/a^{1/4}\to2^{7/8}\)，与上述轴距常数相同。取 \(R\epsilon_0\to r\) 并代入 \(p=\epsilon_0 u\)。由 Fatou 引理，一粒子积分的下极限至少为 \((2\pi)^{-1}\int_{\mathbb R}e^{-r\sqrt{1+u^2}}du/\sqrt{1+u^2}=K_0(r)/\pi\)。无序全平面缩放二点的旋转不变性使这两个轴向界对所有方向成立。得到
\[
 H(r)\ge K_0(r)/\pi,\qquad H(r)\le H(1)e^{1-r}\quad(r\ge1).
 \tag{S7}
\]
这里 \(K_0(r)\) 是修正贝塞尔函数。无限平面连续形状因子展开也给 (S7)，其 \(n\) 粒子项的非负权含 \(\prod_{i<j}\tanh^2((\theta_i-\theta_j)/2)\)。[Lisovyy，原始晶格奇项和，式 (2.1)–(2.4)](https://arxiv.org/pdf/hep-th/0108015#page=3) · [Park，推论 2–3](https://arxiv.org/pdf/2211.13468#page=3) · [Babelon–Bernard，式 (8)–(9)](https://arxiv.org/pdf/hep-th/9206003#page=6)

GKS 在同一格距将无序二点、四点从上控制在临界值。本单位的临界二点为 \(q r^{-1/4}\)，其中 \(q=2^{-1/6}e^{3\zeta'(-1)}<9/16\)。可从菱形格距的已知临界二点振幅 \(2^{1/3}e^{3\zeta'(-1)}\) 独立换算，乘 \((\delta/a)^{1/4}\mu^{1/4}/A\) 即得同一个 \(q\)。为核对上界，对 zeta 函数反射公式取对数导数，有
\[
 -12\zeta'(-1)=\log(2\pi)-1+\gamma-\zeta'(2)/\zeta(2)>19/10 .
\]
其中 \(-\zeta'(2)\ge(\log2)/4+(1+\log3)/3\)，第二项来自 \(x\ge3\) 上 \((\log x)/x^2\) 的积分。用 \(\zeta(2)<5/3,\ \log(2\pi)>1.83,\ \gamma>0.57\) 即可。\(2^{-1/6}<9/10,\ e^{-19/40}<5/8\) 给出所需 \(q\) 的上界。[Bothner，式 (1.13) 的物理分支及临界幅度](https://arxiv.org/pdf/1710.04295#page=4) · [zeta 函数反射公式](https://dlmf.nist.gov/25.4.E2)

取 \(W=[0,1]^2\)。在其中边长 \(1/25\) 的正方形四个顶点各放一个边长 \(1/2000\) 的轴向小方块，例如首顶点取 \((1/4,1/4)\)。每个标记落入自己的小方块时，六个点距均介于 \(b=39/1000\) 和 \(d=3/50\)。由 \(K_0(r)\) 的带正调和系数的幂级数，
\[
 H(r)\ge\frac{K_0(d)}{\pi}\ge\frac{\log(2/d)-\gamma}{\pi}>\frac{23}{25}.
\]
临界四点等于 \(q^2[\,\tfrac14\sum_{\epsilon_i=\pm1,\,\sum\epsilon_i=0}\prod_{k<j}r_{kj}^{\epsilon_k\epsilon_j/2}\,]^{1/2}\)。六项中每项有两条距离在分子、四条在分母，故每项至多 \(d/b^2\)。由此在整个方块乘积上
\[
 q_4\ \ge\ 3(23/25)^2-(9/16)^2\sqrt{3d/(2b^2)}
       =3(23/25)^2-(9/16)^2(100/13)>1/10 .
\]
在其余四点配置上，\(q_4\ge0\) 由随机流不等式给出。对 (S6) 的加权积分只保留这组方块，便得
\[
 \omega>\frac1{20}(1/2000)^8>10^{-28}.
 \tag{S8}
\]
这里直接使用全平面临界四点的精确式，并已在无序侧将其用作上界。[Chelkak–Hongler–Izyurov，注 1.4、式 (1.6)](https://arxiv.org/pdf/1202.2838#page=6) · [修正贝塞尔函数的幂级数](https://dlmf.nist.gov/10.31.E2)

由 \(H(r)\le q r^{-1/4}\) 和 (S7)，有 \(C\le2\pi q(4/7+2)<10\)，其中尾部径向积分为 \(\int_1^\infty re^{1-r}dr=2\)。因 \(|W|=1\)，\(v\le C<10\)。在半径 \(\sqrt2\) 的圆盘上积分得 \(h\le 2\pi q^2(\sqrt2)^{3/2}/(3/2)<7\)。选取
\[
                   \rho=1/20,\qquad \ell=10^{-18}.
\]
式 (S6) 中括号内乘 \((\ell/\rho)^4\) 的因子小于 20，因为 \(\rho C<1/2\)、指数小于 \(7/600\)。又 \(20(\ell/\rho)^4 <\ell^2\,10^{-28}/4\)。因此
\[
 \mathcal X_{\rm normalized}(\ell)\le B-\delta,\qquad
 \delta=\ell^2\,10^{-28}/4=10^{-64}/4,\qquad B=\frac{C}{1-2\ell C}<2C.
 \tag{S9}
\]
这些粗界可以由有理数重放。脚本用对数正项级数夹逼 \(0.57<\gamma<0.58\)，并核对 (S7) 的一粒子项下界所用的 \(\log(2/d)\)。[有理数验证程序](verify_stage33_window_deficit.py)

## 四、返回磁化率和压力的量词

从 (S9) 的固定正耦合 \(\ell\) 做原稿式 (29) 的相关核比较。若 \(X=\mathcal X_{\rm normalized}(\ell)\)，其原始充分区域可延到 \(2\lambda C<2C\ell+C/X\)。由 \(2C\ell+C/B=1\)，
\[
 2C\ell+\frac C X
 \ \ge\ 1+\frac{C\delta}{B(B-\delta)}
 \ >\ 1+\frac{\delta}{4C}
 \ >\ 1+6.25\,10^{-67}.
 \tag{S10}
\]
格距极限在这个返回步骤中只需 \(\lim X_a(\ell)=X\) 和旧区间的加权一、二范数。对每个紧集，都可选略大的内部点获得同一估计。原稿的方窗压力比较与小场二次商识别给出曲率。沿 \(K=K_{\rm sq}-a\) 取任一严格内部的固定耦合，充分小的格距下自由态磁化率有限。自由边界的 GHS 二次上界与正边界的线性磁化下界给 \(m_+=0\)。由单调性 \(t_c(K)\ge\lambda_{\rm ax}a^{7/4}\)，再用 \(a^{7/4}\chi_2\to C_{\rm ax}\) 与 \(\tanh(\lambda_{\rm ax}a^{7/4})/a^{7/4}\to\lambda_{\rm ax}\)，最后从内部逼近得 (S1)。Borel 等定理 1 只提供 \(2\chi_2\tanh t<1\) 的有限晶格起始判据，显示的额外常数来自 (S2)–(S10)。[Borel 等，定理 1](https://arxiv.org/pdf/2404.07079#page=4) · [原稿的加权延拓、压力及判相推论](PAPER.md#proof-of-theorem-24)

其他 \(x<0\) 用精确格距变换 \(a'=|x|a,\ \lambda'=\lambda|x|^{-7/4},\ y'=y|x|^{-15/8}\) 还原，\(C_x=|x|^{-7/4}C_{-1}\)。压力除以 \(a^2\) 前扣除同温度解耦背景，磁化率乘 \(a^{7/4}\)。固定 \(x\) 时压力在 \((\lambda,y)\) 上联合凸且关于 \(y\) 偶；温度和场同时变化时原稿给出了严格违反中点凸性的线段。

**独立成文范围。** 无序侧的全序列压力、零场曲率、命题 A.1 的同格距二阶差商，以及这里的显式正余量可列为同一篇弱耦合论文的结果。命题 B 的三次响应使用 \(x>0\) 的等面内耦合、零场、小 \(|\lambda|\)，联合极限应减去同格距的线性和二次项。\(I_3\) 的符号、一般三变量延拓以及实际临界线振幅仍开放。上述定量结果只对应向解耦临界平面的各向异性路径。正式投稿的优先权判断仍需纳入 Enting 1973 年原文及其勘误。[命题 B 原文](PAPER.md#supplement-cubic-pressure-response-of-ordered-square-layers-at-zero-field) · [历史文献核对](STAGE20_REFEREE_AUDIT.md#文献和审稿结论)

在项目根目录运行以下命令，第一条复算数值界，并在三个双自旋层组成的自由图上对全部 16 个竖键子集复算 (S2) 的 576 个矩阵元。第二条复算原稿的四点与重启比较。两条均已通过。无限体与格距极限的依据见以上比较和所引二维定理。

~~~sh
python3 -B work/manuscripts/equation_of_state/verify_stage33_window_deficit.py
python3 -B work/manuscripts/equation_of_state/verify_stage30_strict_susceptibility.py
~~~
