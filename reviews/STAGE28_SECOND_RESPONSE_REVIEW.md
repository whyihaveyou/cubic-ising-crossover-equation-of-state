# 无序层磁化率的二阶接缝响应独审

审查的是固定 $x<0$、零场、简单立方堆叠的无穷体自由态，沿平面热路径 $K_a=K_{\rm sq}+xa$。设 $s=a^{7/4}$，层间耦合为 $t=\lambda s$，$U_j=s\sum_z G_t((0,0),(z,j))$，$X_a=\sum_j U_j$。零竖耦合的同网格平面量为 $C_a=s\sum_z G_a(z)$。本次从正文式 (16)–(20) 独立核算新推导中的缺边积分、有限窗商和格距幂。记 $C_x=\lim C_a$。[稿件第 6 节](PAPER.md) · [本轮新推导](STAGE28_PUBLICATION_AUDIT.md)

**核算结论。** 沿任意 $a,\lambda\downarrow0$，有
$$
\frac{X_a(\lambda)-C_a-2\lambda C_a^2}{\lambda^2}
\longrightarrow 2C_x^3+D_x,\quad 0\le D_x\le2C_x^3 .
$$
两次向同侧跨层给 $2C_x^3$，回到源层的两次跨层给 $D_x$。后者是同源平面四点与两点函数组成的积分。以下还给出使用同网格二阶系数时的显式余项。稿件中先在固定 $\lambda$ 收敛的压力及场导数不能单独证明这个联合极限。

## 逐条缺边计价

取 $\theta>0$，使 $s\sum_z e^{\theta|az|_\infty}G_a(z)\le B_x$ 对所有足够小的 $a$ 成立。由 (17)，若 $q=2\lambda B_x\le 1/2$，则 $U_j^\theta=s\sum_z e^{\theta|az|_\infty}G_t(z,j)\le B_x q^{|j|}/(1-q)$。这保留了纵坐标的幂次。先对有限自由盒作 GKS、Lebowitz 比较，在终点层零点位 $z$ 上求和。缺失的 $j$ 层到 $j+1$ 层、水平足迹 $S$ 中的竖键带来的损失上界为
$$
\lambda\big[U_j(S)U_{j+1}+U_{j+1}(S)U_j\big].
$$
确切的因子是 $s\cdot (\lambda s)\cdot s^{-2}=\lambda$，来自被比较的磁化率、缺边插值长度以及两项水平和。插值中的关联先用全耦合无限自由态逐点控制，其平移不变性才可用于乘积估计。随盒扩大的绝对上界可求和，故适用于保留有限个贴片的两面扰动。

留两相邻接缝 $j=-1,0$ 内的 $W_R=\{|az|_\infty\le R\}$。这两面外的损失 $\le C_x\lambda q e^{-\theta R}$。其余 $j\ge1$ 或 $j\le-2$ 的几何和为 $O_x(\lambda q^3/(1-q^2))$。于是
$$
0\le U_0-U_0^R\le C_x(\lambda^2e^{-\theta R}+\lambda^4).
$$
只用三维总磁化率上界会把每一远层估为 $O(1)$，从而丢失这项定位的二阶精度。

## 有限接缝展开和格距

以 $N_R/Z_R$ 记 $U_0^R$，分子含因子 $s\sum_z\sigma_0\sigma_z$。两者在 $\lambda$ 的展开均仅含非负偶次项，分别由零竖耦合独立层的翻转及 GKS 得出。分母常数为 1，分子常数为 $C_a$。二阶商系数为
$$
D_{a,R}=s^3\sum_{z\in\mathbb Z^2,\ u,v\in W_R}
G_a(u-v)\left[\langle\sigma_0\sigma_z\sigma_u\sigma_v\rangle_a-
G_a(z)G_a(u-v)\right].
$$
两竖键在同面时各有两个面可选，抵消二阶 Taylor 的 $1/2$。分属不同面时两个外层各含一枚自旋，期望为零。$u=v$ 的项恒零，包括对角自旋的正规化。其余重复标点也纳入原式。

方括号由 GKS 非负，Lebowitz 上界为 $G_a(u)G_a(z-v)+G_a(v)G_a(z-u)$。乘前因子后为两棵三边树。无限范围内每棵的全部和乘 $s^3$ 正好是 $C_a^3$。令 $D_a=D_{a,\infty}$，则 $0\le D_a-D_{a,R}\le C_x e^{-\theta R}$。例如第一棵的树增量是 $u,v-u,z-v$；若 $|av|>R$，则 $|au|+|a(v-u)|>R$，用带指数权的两条边和无权最后一条给界。第二棵交换 $u,v$。

每棵树使用三个独立二维增量，变量变换在格点上亦是双射。连续极限 integrand 的归一为 $a^{-3/4}G_a(u-v)[\langle4\rangle_a-G_a(z)G_a(u-v)]$，因为 $a^6 a^{-3/4}=s^3$。Park 定理 1 使用正质量自由分支的分离点二点和四点极限，按稿件的轴距质量换算。处理任意两标点碰撞，可用公共上界 $g(r)=C_x|r|^{-1/4}$（近零）、$C'_xe^{-c_x|r|}$（远）分别控制三个树因子。向最近格点取整在距零 $O(a)$ 的格元内用 $G_a\le1$；格元外保持常数倍该上界。两棵树的连续乘积在六维可积，非树相邻标点的碰撞集同样为零测集。支配收敛给 $D_a\to D_x$。此处 $x$ 固定；未使用对 $x\uparrow0$ 的统一常数。[Park，定理 1](https://arxiv.org/pdf/2211.13468#page=3) · [原稿的正质量格形与归一](PLANAR_DUAL_IDENTIFICATION_20261121.md)

## 显式选择观察半径

取 $\lambda_R=c_x/(1+R)$，使 $4\lambda_R^2b_{a,R}\le 1/2$ 且 $2\lambda_R B_x\le1/2$。用 Cauchy–Schwarz 分开两接缝和式 (20) 得 $Z_R(\lambda_R)\le\sqrt 2$。GKS 给 $N_R(\lambda_R)\le Z_R(\lambda_R)U_0(\lambda_R)\le C_x'$. 于是 $0\le\lambda\le\lambda_R/2$ 时，$N_R,Z_R$ 各自四阶及以上的尾项都 $\le C_x'(\lambda/\lambda_R)^4$。其二阶系数各 $\le C_x'\lambda_R^{-2}$，分母实值至少 1，故作商的二阶余项也 $O_x(\lambda^4(1+R)^4)$。若只保留“固定 $R$ 的 $O_R$”，应先取 $a,\lambda\downarrow0$ 再令 $R\to\infty$；不能未经估计直接将 $R$ 取为 $\log(1/\lambda)$。

现在可选 $R=1+c_x'\log(1/\lambda)$，常数足够大使树尾以及相邻缺边的指数项均为 $O_x(\lambda^2)$。令 $L=1+\log(1/\lambda)$。由上式
$$
U_0=C_a+\lambda^2D_a+O_x(\lambda^4 L^4).
$$
在前进两层的 $U_2$，完整叠层的 (17) 给 $U_2\le\lambda^2 C_a^3+O_x(\lambda^4)$（高度 2 只许偶步）。下界保留相继两面的同一 $W_R$。二次项两个顺序抵消 $2!$，求和给 $\lambda^2 C_a [s^2\sum_{u,v\in W_R}G_a(u)G_a(v-u)]$，方括号至少为 $C_{a,R/2}^2$。两面分母由式 (20) 与 Cauchy–Schwarz 有 $Z_R^{-1}\ge1-O_x(\lambda^2 R^2)$。增大上述 $c_x'$ 以吸收半径减半，得到 $U_2=\lambda^2C_a^3+O_x(\lambda^4 L^2)$。相同奇偶计数给 $U_1\le\lambda C_a^2+O_x(\lambda^3)$；式 (19) 的单向下界给误差 $O_x(\lambda^3L^2)$。所有 $|j|\ge3$ 的总量由 $q^{|j|}$ 为 $O_x(\lambda^3)$。对称合并可得
$$
 X_a=C_a+2\lambda C_a^2+\lambda^2(2C_a^3+D_a)
                 +O_x(\lambda^3 L^2).
$$
这给开头所写任意网格和小耦合对角列的结论，也说明为何必须先扣同格距一次响应。它是磁化率对层间耦合的二阶响应；热力学压力对外场的二阶导数承担定义磁化率的另一角色。

## 一个可复算的独立有限图检查

取水平层仅两个格点，以未归一平面权 $2^{\mathbf1_{\sigma_1=\sigma_2}}$，层点间关联为 $1/3$。开堆叠五层，源置于中层，置 $s=1$。下例直接计算五个逐层级数商。二阶系数从下层到上层依次为 $64/27,0,16/27,0,64/27$；总系数 $16/3$。中间的 $16/27$ 是 $2(1/3)(1-1/9)$，外层的 $64/27$ 是 $(1+1/3)^3$。枚举检查两个独立的组合因子。

~~~python
from fractions import Fraction as F
from itertools import product
from math import prod
states = list(product((-1, 1), repeat=2))
den = [0]*3
nums = [[0]*3 for _ in range(5)]
for spins in product(states, repeat=5):
    weight = prod(2 if a == b else 1 for a,b in spins)
    bonds = sum(a[0]*b[0]+a[1]*b[1] for a,b in zip(spins,spins[1:]))
    for k in range(3):
        term = weight*F(bonds**k, 2 if k==2 else 1)
        den[k] += term
        for j in range(5):
            nums[j][k] += term*spins[2][0]*sum(spins[j])
assert den[1] == 0
coeff = [(c-a*den[2]/den[0])/den[0] for a,b,c in nums]
assert coeff == [F(64,27),0,F(16,27),0,F(64,27)]
assert sum(coeff) == F(16,3)
~~~

尚待核实的是该二阶项的文献优先权、$D_x$ 的数值或严格更窄界，以及 $x$ 趋零时的量词。此次审查没有据此确认全参数状态方程。

已逐项与落盘后的同伴报告式 (I)–(VI) 比对，校验版本 SHA-256 为 `2dc2e10c4667aa7385b10226a2b7a849125ba5c1231550bdb4685d534f4816d0`。另重放其七层 16,384 构型验证器，得到相同的源层和全体二阶系数。两个程序分别枚举不同层数的同一水平单键例；二维长程输入的证明仍由正文引用的平面定理给出。
