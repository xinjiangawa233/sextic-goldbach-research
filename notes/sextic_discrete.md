# 六次幂反射相关的离散均方与对数幂窗口

2026-12-13 · 条件性纸面候选 · 待独立复审 · 不占用节点号

**结论范围。** 给出了一个同时适用于 N116 和 Goldbach 表示数的证明候选。只假设 Dirichlet GRH（含 RH）。若证明成立，可以排除异常在对数幂长度内以正比例出现，允许孤立异常。没有解决逐点问题，没有使用 OpenAI ERH 稿为已证定理，没有重开 P1 优化。没有 Lean 验证，不主张首创。

## 1. 精确陈述

置 $e(t)=\exp(2\pi i t)$，$X=2N^6$，$L=\log X$，$A\ge1$ 为任意固定实数。取
$$
 P=L^{64(A+8)},\quad J=\lceil P^8\rceil,\quad Q=P^6,\quad
 t_j=2(N+j)^6,\quad 1\le j\le J.
$$
下文 $N$ 为趋于无穷的整数，隐常数允许依赖 $A,f$。参数只为留余量。对偶数 $t$ 定义
$$
 S(t)=2C_2\prod_{p\mid t,\ p>2}\frac{p-1}{p-2},\quad
 C_2=\prod_{p>2}(1-(p-1)^{-2}),\quad
 G(t)=\sum_{k+m=t,\ k,m\ge1}\Lambda(k)\Lambda(m).
$$
依 N115 的 01_interface.md，取固定 N27 剖面 $f(u)=(1/2-u-g(u))\mathbf1_{u<1/2}$，在右端延拓为零。只需固定 Lipschitz、有界、在 $u\ge\gamma=0.4999$ 恒零。
$$
 D_t f(m)=\sum_{d\mid m}\mu(d) f(\log d/\log t),\qquad
 C_t=\frac{\log t}{t S(t)}
 \sum_{1<m<t}\Lambda(t-m)\mu(m)D_t f(m).
$$

**候选定理。** 在上述条件下，一致有
$$
 \boxed{\frac1J\sum_{j=1}^J
 \left(\left|G(t_j)/t_j-S(t_j)\right|^2+|C_{t_j}|^2\right)
 \ll_{A,f} L^{-A}.} \tag{T}
$$

因 $S(t)\ge 2C_2>0$，Chebyshev 不等式给出两个固定阈值的异常总数 $\ll J/L^A$。可同时要求 $|C_t|<0.007$ 及 $G(t)\ge C_2t$。含真素数幂（指数至少 2）的项合计 $O(\sqrt t\log^3 t)$。故除上述异常外，有序素数对数至少 $(C_2/2)t/(\log t)^2$，当 $N$ 足够大。这里直接从 $G$ 得到素数表示，不使用 N115 中依赖其他证书的正性归约。

## 2. 关键输入与证明策略

固定实光滑函数 $0\le v\le1$ 于 $[0,\infty)$，在 $[0,2]$ 等于一，在 $[4,\infty)$ 等于零。记
$$
 F(\alpha)=\sum_{k\ge1}\Lambda(k)v(k/X)e(k\alpha),\qquad
 V(\beta)=\int_0^\infty v(x/X)e(\beta x)\,dx.
$$
在圆群上定义主弧 $\mathfrak M$ 为所有既约 $a/q$，$q\le Q$，半宽 $Q/X$ 的弧（含 $0/1$）。它们两两不交。余集为 $\mathfrak m$。所有积分取弧长，圆周长为 1。

核心是控制**任意平移**的短弧上的次弧能量。仅控制以小分母有理数为中心的弧不够。随后对目标相关做均方展开，出现不带任意符号的六次 Weyl 和，因而可以控制双变量差频。没有把任意加权 Weyl 和当成普通 Weyl 和。

## 3. GRH 下的局部能量

对 $1\le q\le X$，$(a,q)=1$，$0<D\le 1/2$，有
$$
 \int_{-D}^D\left|F(a/q+\beta)-\frac{\mu(q)}{\varphi(q)}V(\beta)\right|^2\,d\beta
 \ll q(1+XD)L^4. \tag{1}
$$
下面给出推导，避免依赖另一份未审预印本中的局部引理。

**3.1 单个本原特征。** 先用固定光滑 $w(y)=v(y)-v(2y)$，支撑在 $[1,4]$，尺度 $1\le Y\le X$。设 $\chi$ 本原，导子 $r\le X$，包括导子 1。令
$$
 B_\chi(\beta)=\sum_n\Lambda(n)\chi(n)w(n/Y)e(\beta n)
 -\mathbf1_{r=1}\int w(x/Y)e(\beta x)\,dx.
$$
对 $w(y)e(\beta Y y)$ 用 Mellin 反演，在 $\Re s=2$ 积分 $-L'/L(s,\chi)$ 乘该变换和 $Y^s$，移至 $\Re s=-1/2$。极点 $s=1$ 给已减的主项，其余为非平凡零点的负贡献及可能的 $s=0$ 项。零点按重数计。沿避开零点的标准高度序列取极限，对固定 $Y,\beta$ 光滑 Mellin 变换任意幂衰减。这里用到经典 Dirichlet 零点计数每单位区间 $O(\log(2r(2+|t|)))$、局部对数导数部分分式公式和函数方程。具体地，在每个足够高的单位段选择离附近零点纵坐标至少 $c/\log(2r(2+|t|))$ 的高度，则水平边对数导数至多对数平方级。左竖线由函数方程及 $3/2$ 上绝对收敛得 $O(\log(2r(2+|t|)))$。

记 $T=C(1+YD)$，取充分大的固定 $C$。当 $|t|>T$ 时，变换的相位 $2\pi\beta Y y+t\log y$ 导数在支撑上绝对值 $\gg |t|$，反复分部积分得 $O_B(|t|^{-B})$，对 $\Re s=-1/2,1/2$ 一致。因此 GRH 下高零点尾逐点 $\ll \sqrt Y L T^{-2}$，平方积分 $\ll YD L^2T^{-4}\ll L^2$。低零点的贡献是
$$
 -\int_0^\infty w(x/Y)e(\beta x)x^{-1/2}
       \sum_{|\Im\rho|\le T} x^{i\Im\rho}\,dx .
$$
把 $\beta$ 积分扩大到实线，Plancherel 后平方积分至多
$$
 \sum_{\rho,\rho'}\left|\int w(x/Y)^2 x^{i(\Im\rho-\Im\rho')}\frac{dx}{x}\right|
 \ll\sum_{\rho,\rho'}(1+|\Im\rho-\Im\rho'|)^{-2}\ll T L^2 .
$$
最后一步对每个零点按单位段求和。左竖线 $|t|\le T$ 部分同理，傅里叶逆变换中 $x^{-1/2}$ 换成 $x^{-3/2}$，双和换成对 $[-T,T]^2$ 的积分并乘 $O(L^2)$，故为 $O(Y^{-2}TL^2)$。左线尾由分部积分得逐点 $O(Y^{-1/2}LT^{-2})$。零点 $s=0$ 的留数项逐点 $O(1)$。从而
$$
 \int_{-D}^D |B_\chi(\beta)|^2d\beta\ll (1+YD)L^2.
$$
求和 $Y=X/2^i\ge1$，权重望远镜相消；剩下尺度小于 1 的 $v$ 仅涉及有界个整数和有界积分。用 Cauchy 或三角不等式得全段 $O((1+XD)L^4)$。由本原换成模 $q$ 的诱导特征，只删底数整除 $q$ 的素数幂，逐点代价 $O(L^2)$，不影响界。

**3.2 加法特征。** 在单位群展开 $e(an/q)=\sum_\chi b_\chi\chi(n)$。有 $\sum|b_\chi|^2=1$，主特征系数为 $\mu(q)/\varphi(q)$。Cauchy 后对至多 $q$ 个特征相加。非单位项再计 $O(L^2)$ 逐点误差，得 (1)。本步骤仅损失 $q$ 而非 $q^2$。

**3.3 平移到任意中心。** 令 $\Delta=4P/J^6\asymp P^{-47}$。则
$$
 \sup_\theta\int_{\|\alpha-\theta\|\le\Delta,\ \alpha\in\mathfrak m}
 |F(\alpha)|^2\,d\alpha\ll X L^{-1}P^{-5}. \tag{2}
$$
事实上取 $R=\lfloor\Delta^{-1/2}\rfloor$。Dirichlet 逼近给 $q\le R,\|\theta-a/q\|\le1/(qR)$。整个弧落在半宽 $D=\Delta+1/(qR)$ 的弧内。$R$ 为固定对数幂，最终小于 $X$。由 (1)，误差能量
$$
 \ll L^4(R+XR\Delta+X/R)\ll L^4(R+X/R).
$$
主项用 $|V(\beta)|\ll\min(X,|\beta|^{-1})$。若 $q\le Q$，次弧限制强迫 $|\beta|>Q/X$，故能量 $\ll X/Q$。若 $q>Q$，整条实线的主项能量 $\ll X/\varphi(q)^2\ll X/q$。合并即得 (2)，其中 $L\le P$。即使大弧中还覆盖其他有理数也无需另行相加，因为 (1) 在整条所选弧上成立。

## 4. 六次 Weyl 和与均方转移

令 $K(u)=J^{-1}\sum_{j=1}^J e(-t_j u)$。例外差频集合 $\mathcal D$ 取所有 $q\le P$、$a\bmod q$ 对应
$$
 \|1440u-a/q\|\le2P/J^6 .
$$
因 $1440=2\cdot6!$，其原像由 $O(P^2)$ 个半宽不超过 $\Delta$ 的弧覆盖。对 $u\notin\mathcal D$ 有
$$
 |K(u)|\ll ((1+\log J)^{25}/P)^{1/64}\ll_A L^{-A-7}. \tag{3}
$$
给出损失核查。五次 Weyl 差分后，相位为线性，斜率为 $\pm1440u h_1\cdots h_5$。由每次展开平方、对已有位移 Cauchy，且平移区间的交仍为区间，
$$
 |K|^{32}\ll J^{-1}+J^{-6}\sum_{r\le J^5}\tau_5(r)
     \min(J,1/(2\|1440ur\|)).
$$
零位移归入首项。分母为零时取 $J$。由 $\tau_5^2\le\tau_{25}$（把两组有序分解在每个素数上配成五乘五非负整数矩阵），平方和 $\ll J^5(1+\log J)^{24}$。对 $1440u$ 用 Dirichlet 逼近至 $\lfloor J^6/P\rfloor$，既约分母满足 $P<q\le J^6/P$，误差不超过 $q^{-2}$。按长度 $\lfloor q/2\rfloor$ 分块，块内相距至少 $1/(2q)$，故上式 min 的和 $\ll(J^5/q+1)(J+q\log(2q))$。其平方和至多再乘 $J$。Cauchy 后
$$
 |K|^{64}\ll J^{-2}+(1+\log J)^{25}(q^{-1}+J^{-1}+J^{-5}+q/J^6).
$$
这证明 (3)。注意 $\log J=O_A(\log L)$，不能误换成 $L$ 的高次幂。

对任意 $B$ 满足 $\int|B|^2\ll XL^3$，令 $U=\mathbf1_{\mathfrak m}FB$。Parseval 与 Chebyshev 素数上界给 $\int |F|^2\ll XL$，故 $\|U\|_1\ll XL^2$。每个半宽 $\Delta$ 的弧上，由 (2) 得 $\int |U|\ll XL P^{-5/2}$。展开平方得
$$
 \frac1J\sum_j\left|\int U(\alpha)e(-t_j\alpha)d\alpha\right|^2
 \le \iint |U(\alpha)U(\beta)K(\alpha-\beta)|d\alpha d\beta
 \ll_A X^2(L^{-A-3}+L^3 P^{-1/2}). \tag{4}
$$
最后一项是固定 $\beta$ 后对例外差频的 $O(P^2)$ 个平移弧求和，再乘 $\|U\|_1$。对 $B=F$ 和下一节的 $B$ 都成立。

## 5. N116 主弧和冻结误差

令 $B(\alpha)=\sum_{1<m\le2X}\mu(m)D_X f(m)e(m\alpha)$。因 $|D_X f|\ll_f\tau$，故 $\int|B|^2\ll_f XL^3$。在 $a/q+\beta\in\mathfrak M$，有
$$
 |B(a/q+\beta)|\ll_{A,f}X^{4/5}. \tag{5}
$$
具体地，展开 $d\mid m$ 并令 $m=dk$，只剩 $d\le X^\gamma$，系数 $\mu^2(d)f(\log d/L)$，内和为
$$
 \sum_{k\le 2X/d,\ (k,d)=1}\mu(k)e(adk/q)e(\beta dk)
$$
（扣除 $m=1$ 花费常数）。先去掉最后一个因子。对 $k\le Y$ 按 $b=(k,q)$ 分组，写 $k=b l$，$b$ 无平方因子且 $(b,d)=1$。剩下 $(l,bd)=1$、$(l,q/b)=1$，在模 $q/b$ 的单位群展开加法特征。每个和化为 $\sum_{l\le Y/b}\mu(l)\chi(l)\mathbf1_{(l,bd)=1}$。

这里使用经典 GRH 推论
$$
 \sum_{l\le Z}\mu(l)\chi(l)\mathbf1_{(l,D)=1}
 \ll_\epsilon Z^{1/2+\epsilon}(qD)^\epsilon,\qquad Z\ge1.
$$
核验途径为在 $\Re s\ge 1/2+\eta$ 上用 GRH 的倒数界 $1/L(s,\chi)\ll_{\eta,\epsilon}(q(2+|\Im s|))^\epsilon$，并以 $\prod_{p\mid D}(1-p^{-1/2-\eta})^{-1}\ll_{\eta,\epsilon}D^\epsilon$ 处理删因子。倒数界可从无零圆盘上对 $\log L$ 用 Borel–Carathéodory 和三圆定理得到，主特征先消去极点，参见 N116 原包 03 第 2.1 节。Perron 取半整数截点、初线 $1+1/\log(2Z)$、高度 $(2Z)^2$，系数绝对值至多 1，截断误差 $O(Z\log(2Z)/(2Z)^2)$。移线至 $1/2+\eta$，横边有高度倒数，竖边付对数及任意小幂，重选 $\eta,\epsilon$ 即得。该推论不需要 EH。

组数和字符数均为对数幂，分部求和复原 $e(\beta dk)$ 再花费 $O(1+Q)$。对 $d$ 求和得 $X^{(1+\gamma)/2+o(1)}$，足以给出 (5)。因此主弧积分 $\ll X^{4/5}Q^3$，这里用 $\|F\|_\infty\ll X$ 及总弧长 $O(Q^3/X)$。

对所有 $t_j$，最终均有 $X<t_j<2X$，卷积系数正好对应冻结权重。由 Lipschitz 性，对 $m\le 2X$ 有
$$
 |D_{t_j}f(m)-D_X f(m)|\ll_f\tau(m)J/(NL).
$$
乘 $\Lambda(t_j-m)$ 后求和并归一化，代价 $\ll_f JL^2/N$。归一化因子 $\log t_j/(t_j S(t_j))\ll L/X$。由 (4) 乘其平方及 (5)，得到 (T) 的 $C_t$ 部分。

## 6. Goldbach 主弧与奇异级数尾部

取 $B=F$，卷积系数为 $G(t_j)$。在主弧令 $F_0(a/q+\beta)=\mu(q)V(\beta)/\varphi(q)$。由 (1) 取 $D=Q/X$ 并求和，
$$
 \int_{\mathfrak M}|F-F_0|^2\ll Q^4 L^4.
$$
故在每个目标上以 $F_0^2$ 替代 $F^2$ 的代价 $\ll Q^2L^2(\sqrt{XL}+Q^2L^2)$。主项等于
$$
 S_Q(t)\int_{-Q/X}^{Q/X}V(\beta)^2e(-t\beta)\,d\beta,\quad
 S_Q(t)=\sum_{q\le Q}\frac{\mu(q)^2c_q(t)}{\varphi(q)^2},
$$
$c_q$ 为 Ramanujan 和。因 $|S_Q(t)|\le\sum_{q\le Q}1/\varphi(q)\ll\log(2Q)$，将积分扩至实线付出 $O(X\log(2Q)/Q)$。连续傅里叶反演给出卷积值 $t$，因为 $0<t<2X$，两个权重在积分区间均为一。

**关键尾部。** 不能直接声称对所有整数 $t$ 有对数幂级的点态截断误差。对每个固定偶数 $t$，绝对收敛的 Euler 积给出 $S_\infty(t)=S(t)$。对平方自由 $q$ 写 $q=de$，$d\mid\operatorname{rad}(t)$，$(e,t)=1$。系数的绝对值恰为 $1/(\varphi(d)\varphi(e)^2)$。记
$$
 B_t=\sum_{d\mid\operatorname{rad}(t)}\frac1{\varphi(d)}=t/\varphi(t)\ll\log\log(3t).
$$
当 $q>P^6$，必有 $e>P^3$ 或 $d>P^3$。第一类总量 $\ll B_t P^{-3/2}$，由 $\sum_e e^{1/2}/\varphi(e)^2<\infty$。第二类中若 $d$ 有素因子 $p>P$，对含该素因子的所有 $d$ 求和恰为 $B_t/p$，故总量 $\ll B_t L/P$，这里 $\sum_e1/\varphi(e)^2$ 吸收入常数。

剩下的 $d$ 必有因子 $P^2<r\le P^3$，只需逐个乘入其素因子直到首次超过 $P^2$。对给定平方自由 $r\mid t$，含 $r$ 的 $d$ 的权重和为 $B_t/r$。而 $r\mid2(N+j)^6$ 等价于 $r/(r,2)\mid N+j$，故
$$
 \frac1J\sum_{j=1}^J\sum_{\substack{P^2<r\le P^3\\r\mid t_j,\ r\ {\rm squarefree}}}\frac1r
 \le\sum_{P^2<r\le P^3}\frac1r\left(\frac2r+\frac1J\right)
 \ll P^{-2}+\frac{\log P}{J}.
$$
所以平均绝对尾部 $\ll(\log L)(P^{-3/2}+L/P+P^{-2}+(\log P)/J)$。逐点绝对尾部 $\ll B_t$，再乘 $O(\log L)$ 即控制平均平方。结合 (4) 和主弧误差即得 (T)。

## 7. 自检、独立复审重点和界限

* 固定 $A=1$ 即 $J=\lceil(\log(2N^6))^{4608}\rceil$。这是极大的渐近阈值，不能给出现实范围内的有限验证收益。即使 $A$ 任意大也不能令 $J/L^A<1$，因为 $J$ 随 $A$ 改变。
* 本论证控制的是真实相邻六次幂目标。前一文件 N116_dilation.md 的实伸缩不会给出本结论。项目旧的 $N^{1/8}$ 窗口分支在此没有作为输入。本次重点在离散传播和 N116；若证明通过，则另得直接 Goldbach 短窗口推论，未对旧路线做数值优化。
* 单点 $C_{2n^6}$ 偏大仍与 (T) 相容。若能从一个坏点推出某个这样的邻域里有 $\gg J/L^b$ 个固定阈值坏点，且 $b<A$，才可矛盾。本文没有该方向的下界。也不能把 (T) 读成所有坏点具有固定最小间距。
* 独立复审应首先攻击 (1) 的零点重数、水平边与诱导特征处理，(2) 的任意中心和主项扣除，(3) 的五次差分与对数损失，(4) 的双变量绝对值及指数，最后检查 (5) 和奇异级数尾部。若 (5) 的 Möbius 输入失败，只影响 $C_t$ 分支。若 (1) 失败，两条分支都受影响。
* 可独立核验的经典输入包括 Dirichlet $L$ 函数显式公式、单位段零点计数、函数方程、GRH 下固定右半带倒数界、Perron、Plancherel 和 Mertens 乘积估计。常用参考为 Montgomery–Vaughan, Multiplicative Number Theory I 与 Davenport, Multiplicative Number Theory（Dirichlet L 函数和显式公式部分）。没有假设新 ERH 预印本已通过验证。
* 本次检索包括 [Althöfer 等的多项式例外集稿](https://arxiv.org/abs/2611.09386)、[Aquila v2](https://hexagonmath.org/pdf/2611.01316v2)、[Languasco–Perelli 的条件短区间论文](https://www.numdam.org/item/AIF_1994__44_2_307_0/)。这些是背景线索，并非 (T) 的黑箱输入。未做穷尽先例比对。项目核对范围为 N115/N116 原包及 N126–128 和上轮实伸缩笔记。
* discrete_checks.py 运行通过，核验平方自由分母的 Ramanujan 公式、光滑因子跨阈值及有限傅里叶均方展开。测试包含浮点复数诊断，不证明渐近不等式。完整论证依靠正文。

## 8. 交给独立审稿人的任务

请以 (T) 原式为唯一目标，逐项输出 PASS、FAIL 或 NEEDS-VERIFICATION。不得把 GRH 推论的常数视为对变化参数自动一致。请重算所有对数幂和归一化，尤其检查 $D$ 可大于 $1/X$ 很多时 (1) 是否成立、任意中心的平移弧覆盖是否遗漏有理主项、以及局部积分向任意六次幂短区间均方的转移。若只能保留较弱结论，分别给出两条分支最强可保留范围。不要把有限样本或项目既有结论当作证明。
