# 无序二维层的格点、质量与自旋观测量

2026 年 11 月 21 日修订。状态方程稿采用方格轴距 \(a\)，Park 与 Chelkak–Izyurov–Mahfouf（CIM）的等半径图形以菱形边长 \(\delta=a/\sqrt2\) 为格距。下述识别适用于全平面且宏观标记两两分离。 [Park，有限图定义与定理 1](https://arxiv.org/pdf/2211.13468#page=2) · [CIM，式 (1.1)–(1.3)、(2.4)](https://arxiv.org/pdf/2104.12858#page=3)

## 面自旋和耦合逐键对应

Park 在图的面上放置自旋。自由边界下，构型的相对权重是所有异号最近邻自旋之间的边权的乘积，每条异号边贡献 \(\tan(\widehat\theta/2)\)。物理二维 Ising 层中，同一比值为 \(e^{-2K_a}\)。选择满足 \(\tan(\widehat\theta/2)=e^{-2K_a}\) 的方格参数，就能逐键对应有限图上的归一化测度。

因此 \(\tan\widehat\theta=1/\sinh(2K_a)\)。在 \(K_a=K_{\rm sq}+xa\) 附近，这等于 \(1-2\sqrt2\,xa+O_x(a^2)\)。CIM 的方格半角为 \(\pi/4\)，式 (2.4) 给 \(\tan\widehat\theta=1+4q+O(q^2)\)。故
\[
 q(K_a)=-x\delta+O_x(\delta^2),\qquad m_0=\lim_{a\downarrow0}2q(K_a)/\delta=-2x .
\]
采用轴距归一时，\(a^{-n/8}=2^{-n/16}\delta^{-n/8}\)。[CIM，式 (2.4)](https://arxiv.org/pdf/2104.12858#page=10)

对 \(x<0\)，有 \(m_0>0\)。Park 定理 1 的第二个分支，在参数 \(\widetilde m<0\) 的记号下，直接给出 \(\Lambda^*\) 的面上、质量 \(-\widetilde m>0\)、自由边界的全平面自旋多点函数。取 \(\widetilde m=-m_0\)，平移整张方格使这些面心与物理自旋的顶点重合。在对应有限自由子图上，异号边集合和上述权重完全相同，标记自旋乘积逐构型一致。重复点按 \(\sigma^2=1\) 化简。取自由热力学极限得到同一全平面态。有序侧使用 Park 的负质量正边界分支，整体对称化保留偶矩。CIM 的有界域多点定理使用该文指定的质量符号和边界条件。 [Park，定理 1](https://arxiv.org/pdf/2211.13468#page=3) · [CIM，定理 1.3 与注 1.4](https://arxiv.org/pdf/2104.12858#page=5)

对 \(x\ne0\)，实际的 \(2q(K_a)/\delta\) 随 \(a\) 变化。为比较分离的偶数个标记，先取 \(0<\epsilon<|m_0|\)。在同一方格参数化下，\(q(K_a)\) 最终落入 \((m_0-\epsilon)\delta/2\) 与 \((m_0+\epsilon)\delta/2\) 之间。格点偶数自旋矩对铁磁耦合由 GKS 单调，因此可夹在两个固定质量的矩之间。对于分离标记，固定符号的全平面缩放函数满足 \(F_{c m}(\mathbf u)=c^{n/8}F_m(c\mathbf u)\)（将同一组权重所处的网格放大 \(c>0\) 倍）。Park 定理 1 给出其在分离点的光滑性，所以两端先各自取格距极限、再令 \(\epsilon\downarrow0\)，即得质量 \(m_0\) 的极限。该步骤不提供碰撞区域中对标记总阶数统一的支配函数。 [Kelly–Sherman 相关不等式](https://doi.org/10.1063/1.1664600) · [Park，定理 1](https://arxiv.org/pdf/2211.13468#page=3)

## 勘误及场的对称性

原稿第 2 节和原说明“Park 分支的对应”末段将相关函数的相等归因于 Kramers–Wannier 变换“保持”偶数自旋插入。这处理由有误。跨温度对偶会把自旋插入与无序插入联系起来。这里的相关函数相等来自上述对同一正质量自由自旋模型的格点平移和权重识别。对偶在此核对的是两种温度参数的关系 \(q^*=-q\)。[旧说明原件](archive/20261121_before_joint_response/PLANAR_DUAL_IDENTIFICATION_20261121.md) · [旧主稿原件](archive/20261121_before_joint_response/PAPER.md) · [CIM，式 (1.2)](https://arxiv.org/pdf/2104.12858#page=3)

三维格点上做 \(\sigma_{z,j}\mapsto(-1)^j\sigma_{z,j}\)，会同时翻转层间耦合符号、把均匀场变成交错场。因此在本文只含均匀场的参数族中，层间耦合偶性由此直接得到的范围是 \(y=0\)。此操作在竖向开边界或偶数层周期边界可逐构型实施，再取热力学极限。对任意参数，全部自旋同时反号给出 \(y\) 的偶性。 [Harbus 等，同一模型的均匀场与交错场变换](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.8.2273)

无序侧联合磁化率命题只使用全平面二点函数、尾界和铁磁不等式。 [联合磁化率证明](JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md)
