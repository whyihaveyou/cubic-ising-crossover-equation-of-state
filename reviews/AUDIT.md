# 状态方程稿的定理核验与复算记录

**充分无序区终审。** 真实三维压力全序列和零场曲率已在 \(x<0,\ 0\le2\lambda C_x<1\) 域内完成独立核对，外场 \(y\) 可取任意固定实数。新增第六个验证器通过 1,068 项有理不等式和 418 项块重叠比较。 [逐式独立复核](STAGE19_DISORDERED_WINDOW_INDEPENDENT_REVIEW.md) · [新验证器](verify_disordered_patch_comparisons.py) · [旧摘要](archive/20261121_before_disordered_patch/PAPER.md)

**边界补证前的分级。** 原推导进度表保留于下。现行稿的命题 A 证明了固定 \(x<0\) 时真实晶格的联合磁化率斜率、统一二次余项及严格充分无序区的指数尾。定理 2 的曲率识别仍须假设近零实场压力增量收敛，三变量全序列压力仍属条件定理 1。第五个验证器在 18 个有限窗口给出 108 项精确偶矩比较。 [终审表](INDEPENDENT_AUDIT_20261121.md) · [联合响应证明](JOINT_SUSCEPTIBILITY_RESPONSE_20261121.md) · [二维输入勘误](PLANAR_DUAL_IDENTIFICATION_20261121.md) · [第五个验证器](verify_overlap_pairing_bound.py)

2026 年 11 月 21 日。模型是简单立方最近邻铁磁 Ising 格，沿二维临界层的热偏离、层间耦合与均匀场同时缩放。主稿的式 (1) 明确定义了同温度背景和每点压力，式 (4) 明确了零场磁化率的参数范围。[独立稿](PAPER.md) · [状态方程原推导](../../critical_slab_pressure_20261118/MAGNETIC_RESPONSE.md)

## 从原推导到稿件

| 核查项 | 成稿使用的论证 |
| --- | --- |
| 热背景和极限顺序 | 每个格距先取三维热力学极限，再减去同一 \(K_a\) 的单层零场压力。用固定宏观窗口及固定层数约束所有格距子列的上下极限，最后使窗口与层数增大。 |
| 有质量的平面输入 | \(x>0\) 对应物理白格的 \(m=-2x<0\)。Park 定理 1 同时给有序全平面正态及对偶无序全平面自由态的多点极限。有序侧各层独立选正负纯态。CIM 有界域定理 1.3 的负质量部分只用在光滑小盘的两点控制上。 |
| 临界层窗口 | 用 CGN 定理 1.2 的全平面磁化场。由 CIM 定理 1.1 指定轴距归一。先在固定分块检验联合块磁化收敛，再用主稿式 (9) 的 Hilbert–Schmidt 范数去掉相邻层重叠的分块误差。 |
| 重合与边界 | 小盘条件磁化给每次自旋插入 \(r^{-1/8}\) 的上界。一次接口插两次，一次外场插一次。舍入重合的标签以自旋绝对值控制。CSZ 引理 8.3 的平方范数界为 \(C_D^n(n!)^{1/4}\)。 |
| 无限面积与无限高度 | 自由层中从外围沿负自旋探索，正圈保证核心未揭示。只对条件揭示历史调用 Gibbs 性质。环带中同时打开键和场，在增量导数中钉线。高度比较删去每 \(h\) 个接口中的一个，所有平移都保留整批均匀场。 |
| 凸性与场导数 | 固定 \(x\) 时有限体权重中的 \((\lambda,y)\) 为线性变量，联合凸性经热力学和缩放两次极限保留。\(x\) 连续性来自 FK 单调耦合和局部两点核控制。非零场另用 Lee–Yang 无零半平面。 |
| 磁化率 | 无序层的端点质量由二维 FK 式 (8.6) 控制。有限图 Lebowitz 微分不等式保留端点，并给整个堆叠的卷积几何级数。在严格余量 \(2\lambda C_x<1\) 内获得空间紧性，块方差与 GHS 随后识别真实零场二阶导数。 |

按原论文逐项核过的输入包括全平面多点极限所用的质量正负约定、近临界矩形穿越的任意边界条件、最近距离积分的阶乘指数、无序层两点函数的指数尾，及有限图四自旋上界。[Park 定理 1](https://arxiv.org/pdf/2211.13468#page=3) · [CIM 定理 1.1 与 1.3](https://arxiv.org/pdf/2104.12858#page=4) · [CGN 定理 1.2 及第 4 节](https://arxiv.org/pdf/1205.6610#page=4) · [近临界 RSW 定理 1.3](https://arxiv.org/pdf/1111.0144#page=3) · [CSZ 引理 8.3](https://ems.press/content/serial-article-files/32169?nt=1#page=53) · [二维 FK 式 (8.6)](https://doi.org/10.1017/fmp.2022.16) · [Lebowitz 原文](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_101.pdf)

11 月 19 日首轮审计指出了把有质量光滑域结论外推到全部符号或有角方盒、以及直接条件于 FK 着色事件的问题。稿中按上表的方法重新组织混合磁场推导。零场交叉论文的精确振幅比值和绝对区间没有用作本文输入。[旧联合审计](../../critical_slab_pressure_20261118/THERMAL_CROSSOVER_AUDIT_20261119.md) · [有序侧补证](../../critical_slab_pressure_20261118/ONE_SIDED_THERMAL_WINDOW_20261119.md) · [无序侧补证](../../critical_slab_pressure_20261118/DISORDERED_THERMAL_WINDOW_20261119.md) · [原自旋揭示补证](../../critical_slab_pressure_20261118/CRITICAL_AMPLITUDE_WINDOW_20261119.md)

## 有限图独立复算

在主目录运行以下四条命令，均以退出码 0 结束。

~~~sh
python3 -B work/manuscripts/equation_of_state/verify_mixed_sources.py
python3 -B work/critical_slab_pressure_20261118/verify_magnetic_response.py
python3 -B work/critical_slab_pressure_20261118/verify_crossover.py
python3 -B work/critical_slab_pressure_20261118/verify_susceptibility_continuation.py
~~~

- 新验证器直接枚举所有自旋，取 \(e^K=2\)，每个配分函数按整数重数与有理 Boltzmann 权求和。周期总高度 4 和 6、薄片厚度 2 和 3 的全部删键偏移，分别在 \(e^H=3/4,1,4/3\) 检验上下界，共 15 次。另在两个周期几何中直接检验同时改变 \(t,H\) 的凸性中点不等式。[混合源验证器](verify_mixed_sources.py)
- 对 \(3\times1\) 平面条和 \(h=2,3,4\)，保留核心、分割柱和外单元。三组正场正耦合均精确满足插值钉线比较、钉线增量因子分解、奇接口/偶接口/单层场三组 Hölder 上界，共 9 个参数实例。每个被钉位置的裸因子是 \(\exp((h-1)t+hH)\)。分母保留核心场与核心竖键，因此其因子在钉线差中恰好抵消。[混合源验证器](verify_mixed_sources.py)
- 磁化率原验证器检查四种开边薄片、36 个有序端点对及三个正场的场方差。核投影脚本重跑 7,380 个粗细簇符号比较，并在两个平面参数上核对投影恒等式。矩阵验证器通过 298 个微分与 149 个有限增量有理数检查。[磁化率验证器](../../critical_slab_pressure_20261118/verify_magnetic_response.py) · [投影验证器](../../critical_slab_pressure_20261118/verify_crossover.py) · [矩阵验证器](../../critical_slab_pressure_20261118/verify_susceptibility_continuation.py)

## 独立性、出版定位与恢复位置

同一分层模型的温度、层间耦合和均匀场缩放权重，Harbus 等人在 1973 年已以齐次假设提出。Liu 和 Stanley 已研究格点解耦处的严格导数恒等式。有限临界双层的局域扰动还与 Junnila、Saksman 和 Webb 的 XOR–Ising 缩放定理相接。本文的可审贡献是全堆叠三变量热力学压力构造、边界与厚度误差、及明确区域中零场格点响应与状态方程的衔接。[Harbus 等](https://doi.org/10.1103/PhysRevB.8.2273) · [Liu 与 Stanley](https://doi.org/10.1103/PhysRevB.8.2279) · [双层局域扰动定理](https://arxiv.org/pdf/1806.02118#page=6)

**目前阶段为可独立送同行审读的数学物理初稿。** 优先性及 CMP 的具体期刊适配度仍需独立评价。第一项外部审读可单独复核式 (11)–(14) 同时存在外场和纵键时的归一与边界条件，再复核从 (17) 的空间紧性到式 (18) 的次序。稿中采用公开可专门检查的充分条件 \(x<0,\ 2\lambda C_x<1\)。更大磁化率区间在项目中另有延拓推导，其端点与真实相界的关系仍需独立论证。[延拓推导](../../critical_slab_pressure_20261118/SUSCEPTIBILITY_CONTINUATION.md)
