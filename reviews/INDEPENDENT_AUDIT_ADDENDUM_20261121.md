# 状态方程稿独立审阅补充

**当前定理。** 对每个固定 \(x<0,\ 0\le2\lambda C_x<1,\ y\in\mathbb R\)，有限支撑块比较已经证明真实压力全序列收敛。主稿定理 2 的零场曲率等于磁化率极限。 [独立复核](STAGE19_DISORDERED_WINDOW_INDEPENDENT_REVIEW.md) · [压力证明](DISORDERED_PATCH_PRESSURE_20261121.md)

**较早版本说明。** 此处保留补证之前的审阅意见。终审核对了 Park 正质量自由分支的逐键识别，补正了早期记录有关对偶和交错场的说法。二维指数尾、三维端点紧性和块方差误差已有证明，小场压力增量的全序列收敛仍是固定 \(\lambda\) 的曲率识别所需假设。独立于该假设的联合磁化率斜率与格距一致余项见正文命题 A。 [终审结果](INDEPENDENT_AUDIT_20261121.md) · [格点与边界勘误](PLANAR_DUAL_IDENTIFICATION_20261121.md) · [联合响应的技术证明](JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md)

日期：2026-11-21  
对象：[PAPER.md](PAPER.md) 与 [INDEPENDENT_AUDIT_20261121.md](INDEPENDENT_AUDIT_20261121.md)

## 结论

稿件可以独立成文，定位应为“二维近临界层叠的弱耦合三变量压力构造及条件性磁化率识别”。它目前不能作为无条件完成的三变量极限定理，也不能作为标准各向同性三维 Ising 模型的自由能结果。为避免摘要和定理标题把条件链读成已完成证明，主稿现将两条主结果标题改为 **Conditional Theorem 1/2**，并把所依赖的统一估计直接列在定理前。

## 逐项量词核对

### 热力学极限和格距极限

主稿式 (1) 的正确量词是：先对固定 \(a>0\)、固定 \(K_a,t_a,H_a\) 取三维矩形盒热力学极限，再令 \(a\downarrow0\)。有限盒边界差只给出标准有限程表面项。若要把式 (15) 的窗口夹逼升级成全序列，必须使用同一个 \(a\)-一致的边界常数，依次控制水平窗口、层数和格距极限。有限验证器没有检查这一统一性。

固定参数的结论应理解为：对每个 \(x\in\mathbb R\)、\(\lambda\ge0\)、\(y\in\mathbb R\)，以及每个有限参数紧集，存在所需的 \(a_0>0\)。主稿不应暗示 \(a_0\) 对全部 \(x,\lambda,y\) 统一。

### 质量符号和二维输入

按 Park 的约定，方格模型的质量参数满足
\[
  \beta=\beta_c-m\delta/2+o(\delta).
\]

在主稿 \(K_a=K_c+xa\) 且 \(\delta=a/\sqrt2\) 的约定下，物理有序侧 \(x>0\) 对应 Park 的 \(m<0\)，可使用正边界分支。物理无序侧 \(x<0\) 对应 \(m>0\)。CIM 的 Theorem 1.3 明确只覆盖 \(m=0\) 和 \(m<0\) 的有界域多点函数，并在 Remark 1.4 说明 \(m>0\) 的对应结果没有由其方法直接给出。

Park 的 Theorem 1 同时给出 \(m<0\) 方格模型的正边界全平面多点函数和 dual lattice 上参数 \(-m\) 的自由多点函数。主稿把后者作为 \(x<0\) 的物理自由层输入时，必须在正式证明中补出一次明确的 Kramers--Wannier/平面自对偶识别，包括：

1. 原始方格自旋所在的顶点、面或对偶格点的约定。
2. \(m\leftrightarrow -m\) 的耦合变换和坐标平移。
3. 自由边界下原始自旋相关与 Park dual 分支之间的精确对应。
4. 该对应对重复插入和所有偶数阶多点函数的保持。

如果正文不补这一段，Lemma 3 和 Lemma 4 在 \(x<0\) 的高阶源矩应标成外部条件输入，而不能写成已由 Park 直接证明。全平面二点函数仍可直接使用 CIM Theorem 1.1，因为该定理覆盖所有 \(m\in\mathbb R\)。

### Borel 等人的各向异性充分条件

Borel--Procacci--Sanchis--Silva 的 Theorem 1 精确条件是
\[
  \tanh(J_s)<[2s\,\chi_d(J_d)]^{-1}.
\]

其有限盒证明先得到
\[
 \chi_{d+s}\le
 \sum_{n\ge0}(2s\tanh J_s)^n\chi_d^{n+1}.
\]

主稿使用更强的 \(2t_a\chi_{2,a}<1\) 作为充分条件是安全的，因为 \(\tanh t_a\le t_a\)，但应明确这是主稿自己的简化条件，不是外部定理的等号条件。令 \(a\downarrow0\) 时还需逐项写出
\[
 a^{7/4}\chi_{2,a}\to C_x,
 \qquad 2t_a\chi_{2,a}\to2\lambda C_x.
\]

### Theorem 1 的可证范围

下列部分属于有限图或标准压力步骤：同温度背景扣除、有限图 GKS/FKG/Hölder、\(y\) 偶性、固定 \(x\) 的 \((\lambda,y)\) 凸性、以及在全序列极限已经存在时把这些不等式传到极限。

下列部分仍属条件性：

- Lemma 3 的阶乘矩控制在全部层标签和碰撞区域上的统一常数。
- Lemma 5 的环带穿越、负自旋探索和竖键源同时存在时的 \(e^{-Ck}\) 比较。
- 式 (13)--(15) 中水平面积、格距和厚度的统一极限交换。
- 跨 \(x\) 的 FK 耦合、块投影的 Hilbert--Schmidt 误差和指数一致可积。
- Lee--Yang 复场局部上界，用于把实轴收敛提升到 \(y\ne0\) 的导数收敛。

因此摘要中的“construct”应理解为构造证明框架和条件性极限，不能省略上述假设。

### Theorem 2 的可证范围

式 (16) 的有限图 Lebowitz 微分不等式和式 (17) 的卷积几何级数是可复用的严格核心。由式 (17) 推出全空间上界需要固定 \(a\) 的自由热力学极限和 \(2t_a\chi_{2,a}<1\)。将其缩放为式 (4) 还需要二维质量尾的 \(L^1\) 控制、\((az,j)\) 中的质量紧性和块方差估计。

式 (18) 中的 GHS 上界和块平铺可给出条件性二阶导数识别。严谨量词是先固定 \(L,h\)，再取 \(a\downarrow0\)，之后令 \(L,h\to\infty\)。式 (5) 的下界必须先固定平面窗口 \(E\)，再令 \(\lambda\downarrow0\)，最后令 \(E\uparrow\mathbb R^2\)。交换顺序会把有限窗口分母错误地当成全平面分母。

## 引用核对

下列引文与主稿用途一致，但其结论边界必须保留：

- Harbus--Hankey--Stanley--Chang (1973) 与 Liu--Stanley (1973) 是缩放假设和解耦导数恒等式的历史背景，不是三维热力学极限证明。
- Park, arXiv:2211.13468, Theorem 1 给出 \(m<0\) 的正边界分支及 dual lattice 上 \((-m)\) 的自由分支。它不直接给出任意 \(m>0\) 有界域多点收敛。
- Chelkak--Izyurov--Mahfouf, arXiv:2104.12858, Theorem 1.1 覆盖全平面二点函数的所有质量符号，Theorem 1.3 覆盖 \(m=0\) 与 \(m<0\) 的有界域多点函数，Remark 1.4 保留 \(m>0\) 缺口。
- Duminil--Copin--Garban--Pete, arXiv:1111.0144, Theorem 1.3 是任意边界条件的近临界 FK-Ising 穿越界，适用于矩形尺寸与 \(a^{-1}\) 同阶且 \(x\) 在紧集内的场景。
- Duminil--Copin--Manolescu, Forum Math. Pi 10 (2022), Theorem 1.13 和式 (8.6) 给出二维 FK-Ising 的 \(L(p)\asymp|p-p_c|^{-1}\) 及连接概率界。把它应用于主稿时需先说明 \(p_b=1-e^{-2K_a}\) 与 \(a^{-1}\) 的线性关系。
- Borel 等人的 Theorem 1 给出 \(\tanh(J_s)<[2s\chi_d(J_d)]^{-1}\)，主稿的 \(2t_a\chi_{2,a}<1\) 是更强的简化条件。

这些论文均不提供三维各向同性自由能闭式，也不提供本稿的全堆叠极限。

## 有限复算结果

以下四条命令于 2026-11-21 在主目录运行退出码均为 0：

```sh
python3 -B work/manuscripts/equation_of_state/verify_mixed_sources.py
python3 -B work/critical_slab_pressure_20261118/verify_magnetic_response.py
python3 -B work/critical_slab_pressure_20261118/verify_crossover.py
python3 -B work/critical_slab_pressure_20261118/verify_susceptibility_continuation.py
```

它们只验证有限状态枚举、有限矩阵不等式、有限投影和有限图因子化。它们没有验证无限层数、无限水平面积、\(a\downarrow0\) 的统一性，也没有验证 Park dual 分支到物理无序层的识别。

## 独立成文判断

**可以独立成文，但应以条件性数学物理研究稿或预印本形式继续整理。** 投稿前最重要的两个补件是：

1. 补齐或明确假设 Park dual 分支与 \(x<0\) 原始自由层的 Kramers--Wannier 识别。
2. 将 Lemma 5、式 (15)、Lee--Yang 导数和式 (18) 的极限交换写成逐行引理，或在标题和摘要中明确它们仍是 proof obligations。

完成这些补件后，稿件可作为弱耦合 crossover 结果独立送审。无论补件是否完成，都不能把它改写成标准三维 Ising 的完整严格解。

