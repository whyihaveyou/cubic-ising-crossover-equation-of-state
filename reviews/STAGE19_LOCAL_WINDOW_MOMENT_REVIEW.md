# 无序平面上混合源有限窗口的独立审阅

2026-11-21。固定 \(x<0\)、\(\lambda\ge0\)、\(2\lambda C_x<1\)、\(y\in\mathbb R\)、水平边长 \(0<L<\infty\) 和整数层数 \(h\ge1\)。背景为相互独立的无限、零场、自由二维层，\(K_a=K_{\rm sq}+xa\)。审阅对象是无序侧压力报告第 4 节的局部输入。[无序侧压力稿](DISORDERED_PATCH_PRESSURE_20261121.md) · [平面参数说明](PLANAR_DUAL_IDENTIFICATION_20261121.md)

**结论。** 同一窗口中的单自旋总和与全部相邻接口的重叠有全序列联合分布极限。所需的指数倾斜在每个固定实 \(y\) 上一致可积。它适用于开边界 \(h\) 层的内部竖键，也适用于将顶面向上竖键纳入后所用的 \(h+1\) 层路径。相邻接口允许共享整层。下面给出固定阶混合矩和粗分块投影两种对角控制，并给出对所有分块精细度同时有效的指数矩界。这里的边界只截断源的支撑，平面自旋背景取无限体。由窗口到三维体压力所需的边界误差另见原稿第 2、3 节。

## 平面质量、方格与碰撞

Park 在 \(\Lambda\) 的面上定义自旋，有限自由域中每一条异号边的相对权重为 \(\tan(\widehat\theta/2)\)。令其等于物理方格的 \(e^{-2K_a}\)，得到 \(\tan\widehat\theta=1/\sinh(2K_a)\)。正方形菱形的半角为 \(\pi/4\)，CIM 的小 nome 展开给 \(\tan\widehat\theta=1+4q+O(q^2)\)。对物理轴距 \(a\) 有
\[
 \delta=a/\sqrt2,\qquad q(K_a)=-x\delta+O_x(\delta^2),\qquad
 m_0=\lim_{a\downarrow0}2q(K_a)/\delta=-2x>0 .
\]
Park 定理 1 在记号 \(\widetilde m<0\) 下同时给 \(\Lambda^*\) 面上的 \(-\widetilde m>0\) 自由分支。选 \(\widetilde m=-m_0\)，平移方格使其面心落在物理自旋点。对应自由有限子图之间，边权和标记自旋逐构型一致。沿此映射取热力学极限。对于 \(n\ge2\) 个分离点，轴距规范是 \(a^{-n/8}=2^{-n/16}\delta^{-n/8}\)，即 Park 右边的 \(C_\sigma^n\) 另乘 \(2^{-n/16}\)。每个奇数矩均由独立零场平面的反号对称消失。[Park，第 2–3 页，有限模型和定理 1](https://arxiv.org/pdf/2211.13468#page=2) · [CIM，式 (2.4)](https://arxiv.org/pdf/2104.12858#page=10)

Park 取固定 \(q/\delta\)。对 \(0<\epsilon<m_0\)，将实际 nome 夹在 \((m_0\!-\epsilon)\delta/2\) 与 \((m_0\!+\epsilon)\delta/2\) 之间。小正 \(q\) 对应较小的 \(K\)，偶数自旋矩随 \(K\) 单调。两端各取固定质量的极限，再用 \(F_{cm}(\mathbf u)=c^{n/8}F_m(c\mathbf u)\) 与分离点处的光滑性令 \(\epsilon\downarrow0\)。这个缩放关系可由同一格点权重同时嵌入 \(\delta\) 与 \(c\delta\) 的格距得到。由此识别近临界路径上的逐点极限。这里没有使用正质量有界域多点定理。[Park，定理 1](https://arxiv.org/pdf/2211.13468#page=3) · [GKS 单调性](https://doi.org/10.1063/1.1664600)

令 \(D=(0,L)^2\)，\(\phi_{a,j}=a^{-1/8}\sigma_{[u/a],j}\) 在小格元上取常值。可将纳入窗口的完整格元上赋此值，在余下边条赋零。若改为直接切割格元，边条面积为 \(O_L(a)\)，每层单源积分和每接口重叠的确定性误差分别为 \(O_L(a^{7/8})\) 与 \(O_L(a^{3/4})\)。写 \(\mathcal K_a\) 为单层场在 \(L^2(D)\) 中的协方差算子，核是 \(a^{-1/4}G_{2,a}([u/a]-[v/a])\) 乘以两个格元的窗口指示。亚临界 \(G_{2,a}(z)\) 由临界全平面二点的 \(C(1+|z|)^{-1/4}\) 控制。舍入给 \(|u-v|\le a(|[u/a]-[v/a]|+\sqrt2)\)，故对于 \(u\ne v\)
\[
 0\le \mathcal K_a(u,v)\le C|u-v|^{-1/4},\qquad
 \mathcal K_a\longrightarrow \mathcal K,\quad
 \mathcal K(u,v)=g_x(u-v),\quad\text{在 Hilbert–Schmidt 范数下}.
\]
确实 \(|u-v|^{-1/2}\) 在 \(D^2\) 可积。同一格元的核值可达 \(a^{-1/4}\)，其对 Hilbert–Schmidt 范数平方的贡献合计 \(O_L(a^{3/2})\)。另由 Schur 行和界 \(\|\mathcal K_a\|_{\rm op}\le c_a:=a^{7/4}\chi_2(K_a)\to C_x\)。该质量极限可由二维近临界指数尾与二点缩放在全平面积分取得。[CIM，定理 1.1、4.13](https://arxiv.org/pdf/2104.12858#page=36) · [Duminil-Copin 与 Manolescu，定理 1.13、式 (8.6)](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/planar-randomcluster-model-scaling-relations/E8E074F59ADD7D40ADED137F37FD4A26) · [本稿单平面质量引理](JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md)

## 固定阶混合矩的直接证明

设 \(X_{a,j}=\int_D\phi_{a,j}\)，\(Y_{a,j}=\int_D\phi_{a,j}\phi_{a,j+1}\)。它们对应 \(a^{15/8}\sum\sigma\) 与 \(a^{7/4}\sum\sigma\sigma'\)。固定有限个带标插入，按独立平面分解其矩。在每层内对偶数标记用随机流高斯配对上界。这个上界对有重复的标号也成立，先取同点标记为一对，用 \(G_{2,a}(0)=1\)，其余按无重复标记的配对递归，所得各项已包含在完整 Wick 配对和中。无重复时，取一个源点，其在有源流与无源流之和中的分量必含另一个源点。对该点作并集界再切换两源即得递归。奇数标记期望为零。[随机流切换引理 2.2](https://arxiv.org/pdf/1311.1937#page=13)

给每个源插入置一个宏观坐标 \(u_i\)。在一项层内配对的乘积中，每个单源顶点出现一次，每个接口顶点最多出现两次，分别来自两个层。任何配对边连接两个不同的插入标号。即使不同层的配对给出相同的一对标号，也只产生平行两边。用上一节的核估计，每条边 \(\{i,j\}\) 贡献 \(C|u_i-u_j|^{-1/4}\)。固定其余变量，积分一个度为二的顶点最多付
\[
 \sup_{v,w\in D}\int_D |u-v|^{-1/4}|u-w|^{-1/4}\,d^2u
 \ \le\ \sup_{v\in D}\int_D|u-v|^{-1/2}\,d^2u <\infty .
\]
度为零或一时也有统一有限界。逐顶点积分说明每个固定阶配对积都可积，包括平行边。原被积函数在几乎所有坐标组上按 Park 定理及逐层独立收敛。支配收敛给所有固定阶的混合矩极限。这个论证保持了共享层的四点及高阶函数。

## 块投影给同一联合极限

对任意固定分块平均投影 \(P\)，各层全部块磁化联合收敛。对实简单测试函数 \(f\)，单层随机变量 \(\int f\phi_a\) 的 \(2n\) 次矩绝对值至多为 \((2n-1)!!\,\langle |f|,\mathcal K_a|f|\rangle^n\)。二点算子的行和界、固定阶收敛及该次高斯阶数增长给出矩的唯一确定性。有限维用 Cramér–Wold，各层取独立乘积。粗化接口为 \(Y_{a,j,P}=\langle P\phi_{a,j},P\phi_{a,j+1}\rangle\)，因此是块磁化向量的多项式。

写 \(Q=I-P\)。正交性给 \(Y_{a,j}-Y_{a,j,P}=\langle Q\phi_{a,j},Q\phi_{a,j+1}\rangle\)。相邻两层场独立且居中，展开平方，在任一正交基中求和得到
\[
 \mathbb E|Y_{a,j}-Y_{a,j,P}|^2
     =\operatorname{tr}[(Q\mathcal K_a Q)^2]
     =\|Q\mathcal K_a Q\|_{\rm HS}^2 .
\]
先固定投影取 \(a\downarrow0\)，再使递细网格的 \(P\uparrow I\) 强收敛。极限核是 Hilbert–Schmidt 算子，故右侧在此顺序下趋零。对有限多个接口用均方误差求和或并集界得到联合逼近。相邻两个残差也可条件于共享层，此时两个外层独立且居中，交叉二阶项为零。共享层的高次混合矩仍保留。与未改变的线性单源放在同一有限维向量中，可用收敛逼近定理得到联合弱极限。

## 带任意实场的指数一致可积

固定窗口用 \(m=h\) 或 \(h+1\) 个层，令 \(A\) 为这 \(m\) 个层的开路径邻接矩阵。令 \(d\in\{0,1\}^m\) 指定加场的层，包括只对前 \(h\) 层加场的情形。取 \(P=I\) 或任意分块平均投影。两者都在小格元基中保非负。对
\[
 Z_{a,P}=\lambda\sum_{j=1}^{m-1}\langle\phi_{a,j},P\phi_{a,j+1}\rangle
                +y\sum_j d_j\langle 1,\phi_{a,j}\rangle
\]
选 \(p>1,\ \rho<1\)，使对所有充分小的 \(a\) 有 \(2p\lambda c_a\le\rho\)。这个选择与 \(y\) 无关。整体反号可取 \(y\ge0\)。展开任意固定阶幂，系数均非负，逐层应用配对上界可由协方差同为 \(\mathcal K_a\) 的高斯层对应阶矩控制。即使 \(P\) 本身无限秩，每个固定格距的小格元自旋场及其协方差只有有限秩。

在协方差平方根表示中，高斯指数为 \(\tfrac12 z^\top T z+b^\top z\)，\(z\) 为标准正态，
\[
 B=\mathcal K_a^{1/2}P\mathcal K_a^{1/2},\qquad
 T=p\lambda A\otimes B,\qquad
 b=p|y|\,d\otimes\mathcal K_a^{1/2}1 .
\]
因 \(0\le B\le\mathcal K_a\)，\(\|T\|\le2p\lambda c_a\le\rho\)。路径对角为零，故 \({\rm tr}\,T=0\)。其余两项满足
\[
 {\rm tr}\,T^2\le 2(m-1)(p\lambda)^2\|\mathcal K_a\|_{\rm HS}^2,\qquad
 \|b\|^2\le p^2y^2\|d\|^2|D|c_a .
\]
这里 \({\rm tr}\,A^2=2(m-1)\)。正算子 \(0\le B\le K\) 有 \({\rm tr}B^2\le{\rm tr}K^2\)，因为 \({\rm tr}(K-B)(K+B)\ge0\)。轴距无量纲因子也可直接从原格点矩阵 \(\Gamma=(G_{2,a}(u-v))_{u,v\in W}\) 核对。对完整格元，\(\|\mathcal K_a\|_{\rm HS}^2=a^{7/2}{\rm tr}\,\Gamma^2\)。

每个固定格距，\(\|T\|<1\) 保证高斯变量 \(e^{|\frac12 z^\top Tz+b^\top z|}\) 可积，因此可在该有限维高斯积分中逐阶求和。将固定阶比较求和，再用平方完成公式与 \({\rm tr}\,T=0\)，得到
\[
 \log\mathbb E_0 e^{p Z_{a,P}}
 \le -\tfrac12\log\det(I-T)+\tfrac12 b^\top(I-T)^{-1}b
 \le \frac{{\rm tr}\,T^2}{4(1-\rho)}
       +\frac{\|b\|^2}{2(1-\rho)} .
\]
最后一步对每个 \(|t|\le\rho\) 使用 \(-\log(1-t)-t\le t^2/[2(1-\rho)]\)。所得界对小格距和所有上述投影一致。线性实场只改变 \(y^2\) 项，故任意固定实 \(y\) 均可使用，也可在任意紧 \(y\) 区间取统一界。由联合弱收敛与此 \(L^p\) 界，两个实际窗口的指数矩各自沿全序列收敛。所有窗口矩母函数由 Jensen 下界为一，故其商与对数按常规连续演算传递。

固定阶直接证明也可绕开粗化极限。令 \(m_{a,n}=\mathbb E_0 Z_{a,I}^n\)，将 \(y\) 取绝对值后由铁磁偶矩的非负性有 \(m_{a,n}\ge0\)。上面的行列式界给
\[
 0\le \mathbb E_0 e^{Z_{a,I}}-\sum_{n=0}^{N}\frac{m_{a,n}}{n!}
       \le p^{-(N+1)}\mathbb E_0 e^{p Z_{a,I}} .
\]
因此逐层混合矩的极限与级数截断相容。严格余量给出的 \(p>1\) 仅需略大于一。有限窗口的这个结论既没有采用任意倍数倾斜的一致界，也未将它作为假设。

## 共享层的有限反例核对

取三层，每层两自旋的联合概率为 \((1+c\sigma_1\sigma_2)/4\)，\(c=1/3\)，层间独立。记 \(U=X\cdot Y,V=Y\cdot Z,S=\sum_i(X_i+Y_i+Z_i)\)。独立分布枚举了全部 64 个构型，得到
\[
 \mathbb E UV=0,\quad \operatorname{Cov}(U^2,V^2)=4c^2(1-c^2)=32/81,
 \qquad\mathbb E[(U+V)S^2]=8(1+c)^2=128/9.
\]
投影到两点常数后 \(\mathbb E|U-U_P|^2=(1-c)^2=4/9\)，与协方差在非常数方向的唯一特征值平方相同。这给出把共享接口当成独立源会改变四阶矩的具体例子。此外重放原有两个验证器，分别通过 18 个窗口中最高十二阶的 108 项重叠矩检查与两组精确块投影误差检查。[重叠矩检查](verify_overlap_pairing_bound.py) · [分块投影检查](../../critical_slab_pressure_20261118/verify_crossover.py)

在固定的无序弱耦合区域，局部混合源收敛和指数一致可积两项均通过审阅。无限窗口、层厚和零场背景压力的比较采用不同的估计，须与局部结果分别核对。
