# 六次幂短窗口内的反射素数回返与乘性代理检验

2026-12-13 · 条件性纸面候选，待独立复审 · 不占用节点编号

**结论。** 上轮第 5 节给出的具体乘性翻号代理，无法同时满足上一轮离散均方定理的全强度版本。只检验 $A=12$ 已经够用。证明不要求它通过逐特征扭转估计。另得到一条适用于真实 N116 的必要条件。仍未解决 N116，未排除所有可能的乘性代理，未作 Lean 验证。

## 1　输入和目标

令 $X=2N^6$，$L=\log X$，$A=12$，$P=L^{64(A+8)}$，$J=\lceil P^8\rceil$，$Q=P^6$，$t_j=2(N+j)^6$，$1\le j\le J$，$\mathbb E_j$ 表示这 $J$ 项的等权平均。所有结论均为 $N\to\infty$ 的渐近式，固定对数幂最终小于任意正幂。记 $e(x)=\exp(2\pi i x)$，$\Lambda$ 含素数幂，非正自变量取零。

使用同包 inputs/sextic_discrete.md 的 Dirichlet GRH 条件、主弧误差式 (1)、任意权次弧式 (4) 及真实 $\mu$ 的 (T)。该稿已有用户反馈 PASS，未见单独审稿文本。本文需要其证明内的引理，不能仅由 (T) 的最终陈述推出。使用 inputs/01_interface.md 的 $f,D_t f,S(t)$ 和 inputs/multiplicative_transfer.md 中构造的集合；本文对后者所需的关键性质逐项说明。仅第 7 节额外使用 N20 小因子绝对尾。

定义
$$
 \mathcal A_X(b)=\mathbb E_j\sum_{1<m<X}b_m\Lambda(t_j-m).
$$
权重 $b$ 可依赖 $X$ 以及整个指定窗口，但在 $j$ 间固定。以下上界对 $|b_m|\le C\tau(m)$ 一致。若 $b$ 非负且仅支撑于奇数，令 $M=\sum_m b_m$，则
$$
 \boxed{c(\log L)^{-6} M-O_C(XL^{-6})
 \ \le\ \mathcal A_X(b)\ \le\
 C'(\log L)^6 M+O_C(XL^{-6}).} \tag{R}
$$
因此 $M\gg X/L^2$ 时获得非平凡下界。对任意非负权不限制奇偶，上界仍然成立。这里没有声称逐个 $m$ 或逐个 $j$ 都有素数。

## 2　平均后的主弧公式

设 $\rho_p(m)=\#\{u\bmod p:2u^6=m\bmod p\}$，
$$
 g_p(m)=\frac{1-\rho_p(m)}{p-1},\quad
 g_q(m)=\prod_{p\mid q}g_p(m)\quad(q\text{ 平方自由}),\qquad
 K_Q(m)=\sum_{\substack{q\le Q\\ q\ {\rm sf}}}g_q(m),
$$
空积为 1。我们先证
$$
 \mathcal A_X(b)=\sum_{1<m<X} b_m K_Q(m)+O_C(XL^{-7}). \tag{5}
$$

沿用离散稿的 $F,V,v,\mathfrak M,\mathfrak m$。置 $B(\alpha)=\sum b_m e(m\alpha)$，则 $\int|B|^2\ll_C XL^3$。因为 $X<t_j<2X$，$F B$ 的目标系数恰为所需和。由该稿 (4) 和 Cauchy，次弧平均绝对值 $\ll_C X(L^{-15/2}+L^{3/2}P^{-1/4})$。主弧上用 $\mu(q)V(\beta)/\varphi(q)$ 替换 $F$，全体主弧的平方误差 $\ll Q^4L^4$，故系数误差 $\ll_C Q^2L^2\sqrt{XL^3}$。

对每个 $m$，替换后的因子为
$$
 \sum_{q\le Q}\frac{\mu(q)c_q(t_j-m)}{\varphi(q)}
 \int_{-Q/X}^{Q/X}V(\beta)e(-(t_j-m)\beta)\,d\beta,
$$
$c_q$ 为 Ramanujan 和。为处理靠近零的端点，记 $y=t_j-m>0$。若 $y\ge X/\sqrt Q$，上式积分为 $1+O(Q^{-1/2})$。确实，$V$ 由半轴上 $v(x/X)$ 变换而来，分部积分两次给 $V(\beta)=-1/(2\pi i\beta)+O(1/(X\beta^2))$。对第一项的振荡尾积分再分部积分，误差 $\ll X/(Qy)$；对余项绝对积分为 $O(1/Q)$。全线对称反演值为 $v(y/X)=1$。在其余 $y$ 用 $O(\log(2Q))$ 的粗界。

为避免把端点误差乘以 $Q$，设 $U_Q(y)=\sum_{q\le Q}| \mu(q)c_q(y)|/\varphi(q)$。由于平方自由 $q$ 时 $|c_q(y)|\le(q,y)$，展开最大公因子得到
$$
 U_Q(y)\ll\log(2Q)\sum_{d\le Q,\ d\mid y}1.
$$
这里对 $q=de$ 用 $\varphi(d)/\varphi(q)=1/\varphi(e)$。故对任一长度 $Z$ 的整数区间有
$$
 \sum_y U_Q(y)^2\ll (\log(2Q))^2\{Z(\log(2Q))^3+Q^2\},
$$
因为 $\sum_{d,e\le Q}1/[d,e]\ll\log^3(2Q)$。与 $\sum|b_m|^2\ll XL^3$ 配合，远端和近端总误差分别
$\ll_C XL^{3/2}(\log(2Q))^{7/2}Q^{-1/2}$ 和
$\ll_C XL^{3/2}(\log(2Q))^{9/2}Q^{-1/4}$，$Q^2$ 项最终可吸收。

最后，$t_j\bmod q$ 以 $q$ 为周期。每个 $q$ 的平均替换成完整周期的误差至多 $2q/J$，因为 $|c_q|/\varphi(q)\le1$。直接将此误差求和会损失过多，因此先按完整周期的绝对均值估计。具体地，对完整周期上的非负函数 $|c_q(2u^6-m)|/\varphi(q)$，余段误差至多完整平均乘 $2q/J$。再将 $m$ 求和提前，固定每个完整周期的 $u$，有
$$
 \sum_m |b_m|\frac{|c_q(2u^6-m)|}{\varphi(q)}
 \le \sum_{d\mid q}\frac{\varphi(d)}{\varphi(q)}
 \sum_{\substack{m<X\\ m\equiv 2u^6\bmod d}} C\tau(m)
 \ll_C XL\frac{\tau(q)^2}{\varphi(q)} .
$$
最后一步将约数按 $\le\sqrt X$ 的小因子配对，单个剩余类的和 $\ll (X/d)L\tau(d)+\sqrt X$，代入后用 $\sum_{d\mid q}\tau(d)\le\tau(q)^2$ 和 $Q\ll\sqrt X$。由 $\varphi(q)\gg q/\log(2q)$、$\sum_{q\le Q}\tau(q)^2\ll Q\log^3(2Q)$，总误差 $\ll_C XL(Q/J)\log^4(2Q)$ 足够。CRT 分解完整平均；在素数上 $c_p(y)=p\mathbf1_{p\mid y}-1$，乘 $\mu(p)/\varphi(p)$ 后平均就是 $g_p(m)$。得到 (5)。

## 3　截断局部因子的正性

对奇素数，$|g_p|\le 5/(p-1)$，且 $\rho_p\le p-1$（$m=0\bmod p$ 时为 1），故 $1+g_p>0$。$p=2$ 时奇数输入给 $1+g_2=2$，偶数给 0。每个 $g_p$ 在模 $p$ 下均值为 0。由 Mertens 乘积，
$$
 |K_Q(m)|\le \prod_{p\le Q}(1+|g_p(m)|)\ll (\log L)^5.
$$
令 $y=\sqrt L$，$D_y=\prod_{p\le y}p=X^{o(1)}$。对所有奇数 $m$，
$$
 Z_y(m)=\prod_{p\le y}(1+g_p(m))\gg(\log L)^{-5}.
$$
小素数单独处理。有限乘积展开后有两类差项。

**光滑尾。** 对 $d\mid D_y,\ d>Q$ 的 $g_d$ 之和按一个完整周期求平方均值。不同 $d$ 正交，因为总有只出现一次的素因子。故均方至多
$$
 \sum_{d\mid D_y,\ d>Q}\prod_{p\mid d}\mathbb E g_p^2
 \le Q^{-1/2}\prod_p(1+\sqrt p\,\mathbb E g_p^2)\ll Q^{-1/2}.
$$
$\mathbb E g_p^2\ll p^{-2}$。按整周期覆盖 $m<X$ 只增加有界倍数。

**含大素因子的和。** 记 $R(m)=\sum_{q\le Q,\ q\ {\rm sf},\ P^+(q)>y}g_q(m)$。取 96 次矩。每个有序元组对应模数至多 $Q^{96}$，将 $m<X$ 的均值换成整周期，所有误差共 $O(Q^{192}/X)$，因为 $|g_p|\le1$。若任一素数只出现在一项中，完整平均为零。剩下的项对每个 $q_i$ 插入 $(q_i/y)^{1/3}\ge1$，对完整平均的绝对值求和，放开大小限制得
$$
 \frac1X\sum_{m<X}|R(m)|^{96}
 \ll y^{-32}\prod_p\left(1+
  \sum_{r=2}^{96}{96\choose r}p^{r/3}\mathbb E|g_p|^r\right)+O(Q^{192}/X)
 \ll L^{-16}.
$$
局部余项 $O(p^{-4/3})$。放宽后即使各 $q_i$ 失去大因子约束，外面的 $y^{-32}$ 已在原元组上提取。

因此除 $O(XL^{-15})$ 个整数外，两类误差均不超过固定小常数乘 $(\log L)^{-5}$。坏集上用 Cauchy 与 $\sum|b_m|^2\ll_C XL^3$，再乘 $(\log L)^5$ 会多出慢变因子。为精确保留 (R) 中的 $XL^{-6}$，上述 Markov 实际给出 $O(XL^{-16}(\log L)^{480}+XQ^{-1/2}(\log L)^{10})=O(XL^{-15.5})$，足以吸收。结合 (5) 得 (R)。这是针对集合的统一下界，不是假定每个截断奇异级数均为正。

## 4　要检验的代理与精确的窗口下界

使用 inputs/multiplicative_transfer.md 第 5 节同一构造。$H_i=2n_i^6$，$H_{i+1}\ge H_i^4$，$S(H_i)\ll1$，$G(H_i)\gg H_i$。令
$$
 E_i=\{p\ge H_i/(\log H_i)^4:p,\ H_i-p\ {\rm 均为素数}\},\quad E=\bigcup_i E_i,\quad
 s(m)=\mu(m)(-1)^{\#\{p\mid m:p\in E\}} .
$$
固定 $X=H_i,N=n_i$，只看从下一项开始的窗口，不包含中心。上轮第 3 节的二类筛与真素数幂删除给
$$
 |E_i|\gg X/L^2,\quad
 |E_i\cap[1,Y]|\ll Y/L^2\quad (X/L^4\le Y\le X),
 \qquad |E_h|\ll H_h/(\log H_h)^2.
$$
前两个界只需 $G(X)\gg X$ 与 $S(X)\ll1$。对上界，筛两线性式 $p,X-p$，$\log Y\asymp L$。以下结果无需假定第 5 节已获独立审查。

定义
$$
 C_t(a)=\frac{\log t}{t S(t)}\sum_{1<m<t}\Lambda(t-m)a(m)D_t f(m),\qquad
 D_t f(m)=\sum_{d\mid m}\mu(d)f(\log d/\log t).
$$
**结论。** 这个特定 $s$ 满足
$$
 \boxed{\mathbb E_j |C_{t_j}(s)|^2
 \gg L^{-2}(\log L)^{-14}.} \tag{W}
$$
因而不可能在相同窗口满足 $O(L^{-12})$。$X$ 跑遍所选无穷子列，结论中的对数因子指数留有余量。

证明。考虑不带奇异级数分母的量
$$
 U_j(a)=\frac L X\sum_{1<m<X}\Lambda(t_j-m)a(m)D_X f(m).
$$
对 $|a|\le1$，
$$
 U_j(a)=\frac{L t_j S(t_j)}{X\log t_j}C_{t_j}(a)+O(X^{-1/8}).
$$
因 $t_j-X\ll X^{5/6}J$，被截去的项用 $\tau(m)\ll X^{o(1)}$；冻结 $D_X$ 的误差由 $f$ 的 Lipschitz 性给出 $O(JL^2/N)$。系数为 $O(\log L)$。真实 $\mu$ 的均方定理 (T) 因而给 $\mathbb E_j |U_j(\mu)|\ll L^{-6}\log L$。

将 $s-\mu$ 分成当前块的改变和此前块的改变。设 $s_{<i}$ 只翻此前的素数。$m<X$ 上未来块不起作用。当前块每个 $p\in E_i$ 在 $m=p$ 贡献
$$
 (s(p)-s_{<i}(p))D_X f(p)=2\cdot(1/2)=1 .
$$
由 (R) 这些项在 $U_j$ 中的平均贡献 $\gg 1/(L(\log L)^6)$。若 $m=pk,\ 1<k\le L^4$，含 $p$ 的除数全部越过 $f$ 的支撑，其余处在仿射段，所以
$$
 D_X f(pk)=\sum_{d\mid k}\mu(d)(1/2-\log d/L)=\Lambda(k)/L .
$$
当前块复合项系数的绝对和至多
$$
 \frac2L\sum_{1<k\le L^4}\Lambda(k)\,\#(E_i\cap[1,X/k])
 \ll X\log L/L^3 .
$$
没有两个当前块素数同时整除 $m$。用 (R) 的上界，复合项在 $U_j$ 的绝对平均 $\ll (\log L)^7/L^2$。以下两节证明此前各块合计的有符号平均为 $o(1/(L(\log L)^6))$。于是 $\mathbb E_j U_j(s)\gg1/(L(\log L)^6)$，用 Cauchy 和 $S(t_j)\ll\log L$ 得 (W)。

## 5　旧块中较大的翻号素数

设 $Z=\exp(L^{9/10})$，$s_{\rm sm}$ 只翻此前不超过 $Z$ 的素数。因稀疏性，以前最大的翻号素数不超过 $X^{1/4}$。对每个旧块 $H_h$，以二类筛给出的计数上界分部求和，
$$
 \sum_{p\in E_h}1/p\ll\frac{1+\log\log H_h}{(\log H_h)^2}.
$$
由于 $\log H_{h+1}\ge4\log H_h$，求和给出
$$
 \sum_{p\in \cup_{h<i} E_h,\ p>Z}1/p\ll L^{-9/5}\log L .\tag{7}
$$

对 $p\le X^{1/4}$，$Y=X/p$，所需的一阶绝对矩为
$$
 \sum_{k\le Y}|D_X f(pk)|\ll_f \frac{Y\log L}{L}. \tag{8}
$$
证明如下。把 $f$ 在负半线作固定紧支撑 $C^1$ 分段光滑延拓，二阶导数有界变差。其傅里叶变换 $\widehat f(v)\ll (1+|v|)^{-3}$。由反演，除数和对应局部乘积 $\prod_{r\mid pk}(1-r^{iv/L})$，这里 $r$ 为素数。其绝对值不超过 $2F_v(k)$，$F_v(k)=\prod_{r\mid k}|1-r^{iv/L}|$，即使 $p\mid k$ 也成立。各非平凡素数幂上的值至多 2。按精确素数幂分解 $\log k$，
$$
 \sum_{k\le Y}F_v(k)\log k
 \le \sum_{a\le Y}F_v(a)\sum_{r^j\le Y/a}2j\log r
 \ll Y\sum_{a\le Y}F_v(a)/a .
$$
再加 $\log(Y/k)\le Y/k$。右边的调和和由 Euler 积至多为
$$
 O(1)\exp\left(\sum_{r\le Y}\min(2,|v|\log r/L)/r\right)
 \ll\min((1+|v|)^2,L^2).
$$
在 $X^{1/(1+|v|)}$ 切分并用 Mertens 即得。乘 $\widehat f$ 的绝对值积分花费 $O(\log L)$，且 $\log Y\asymp L$，故 (8) 成立。

由 (7)、(8)，$|(s_{<i}-s_{\rm sm})D_X f|$ 的总和 $\ll X L^{-14/5}(\log L)^2$。用 (R) 上界再乘 $L/X$，对 $U_j$ 的绝对平均贡献 $\ll L^{-9/5}(\log L)^8$，足够。

## 6　旧块中较小的翻号素数

此处需有符号消去。对 $q\le Q$、任意 $a$、任何前缀 $Y\le X$ 和固定 $B>0$，有
$$
 \left|\sum_{1<m\le Y}s_{\rm sm}(m)D_X f(m)e(am/q)\right|\ll_{A,B}XL^{-B}.\tag{9}
$$
写 $\mathcal P$ 为这些小翻号素数，展开
$$
 s_{\rm sm}(m)=\mu(m)\sum_{r\mid m,\ r\ {\rm sf},\ p\mid r\Rightarrow p\in\mathcal P}
 (-2)^{\omega(r)} .
$$
截断至 $r\le X^{1/100}$。由 $\sum_{m\le X,r\mid m}\tau(m)\ll (X/r)\tau(r)L$，取 $\eta=1/\log Z$，尾部绝对值至多
$$
 \ll XL e^{-L^{1/10}/100}
 \prod_{p\in\mathcal P}(1+4p^{-1+\eta})
 \ll XL e^{-L^{1/10}/100}.
$$
最后的常数允许依赖固定序列，由 (7) 前的可和性及 $p^\eta\le e$ 得到。

保留部分展开 $d\le X^{0.4999}$，令 $l=[r,d]$。在 $m=lk$ 上若 $l$ 非平方自由则为零，否则取出 $\mu(l)$，内和为 $(k,l)=1$ 上 $\mu(k)e(alk/q)$ 的前缀。按上轮离散稿第 5 节的 GRH 特征估计，分组 $(k,q)$ 后得到 $O_\epsilon(X^\epsilon\sqrt{X/l})$，此处 $q$ 是固定对数幂。求和用 $l\ge d$，故总计至多 $X^{0.01+(1+0.4999)/2+o(1)}$。这证明 (9)。

(9) 通过分部求和可用于 $|\beta|\le Q/X$ 的主弧，损失 $O(1+Q)$。主弧总长 $O(Q^3/X)$，$\|F\|_\infty\ll X$，可付任意固定对数损失。次弧由离散稿式 (4) 直接得平均绝对值 $\ll XL^{-15/2}$。乘 $L/X$ 后可忽略，$\mu$ 部分同第 4 节。至此 (W) 证明完毕。

## 7　对真实算术行的两个推论

### 7.1　共享素数的下界

若 $G(X)\ge cX$，令 $M_X=\{p\text{ 奇素数}:X-p\text{ 素}\}$。删掉真素数幂和 2，得 $|M_X|\gg_c X/L^2$。则
$$
 \mathbb E_j\#\{p\in M_X:t_j-p\text{ 素}\}
 \gg_c \frac{X}{L^3(\log L)^6}. \tag{10}
$$
对指示使用 (R)，每个 $j$ 至多删 $O(\sqrt X\log X)$ 个真素数幂，剩余的 $\Lambda$ 权至多 $2L$。这证明 (10)。对每个 $j$，$X\ne t_j$，用 inputs/multiplicative_transfer.md 第 3 节的上界筛，筛 $p,X-p,t_j-p$。对 $r>3$ 且 $r\nmid X t_j(t_j-X)$ 的素数禁三个不同类，其余不筛，取限 $X^{1/20}$，小端点单独计。因 $0<Xt_j(t_j-X)\le X^{O(1)}$，得到统一上界 $\ll X(\log L)^3/L^3$。故至少 $\gg_c J/(\log L)^9$ 个不同的 $j$ 各有 $\gg_c X/(L^3(\log L)^6)$ 个共享素数。这里“共享”指 $p$ 同时出现在 $X$ 与 $t_j$ 的素数表示中。该推论要求中心已有正质量，不推出坏中心也有表示。

### 7.2　若 N116 真的出现正异常

沿无穷子列设 $C_X(\mu)\ge c>0$。令 $w(m)=\mu(m)D_X f(m)$。由 N20 先固定充分小的 $\rho$ 令小因子绝对尾至多 $c/4$。大因子区 $|w|\le B_\rho$，故删去 $X-m$ 为真素数幂或等于 2 的项只花费 $o(1)$。由此取
$$
 T_X=\{1<m<X:P^-(m)>X^\rho,\ X-m\text{ 奇素数},\ w(m)>0\}.
$$
与 N128 式 D1 类似，删去负项只增加和，故
$$
 \sum_{m\in T_X}w(m)\ge c S(X)X/(2L^2).
$$
由 (R) 与真实 $\mu$ 的 (T)，同一批正权在邻窗中必须被其余位置的负净贡献抵消：
$$
 \boxed{\mathbb E_j\frac L X\sum_{\substack{1<m<X\\m\notin T_X}}
 \Lambda(t_j-m)w(m)
 \le -c_f' \frac{cS(X)}{L(\log L)^6}.} \tag{11}
$$
对每个固定 $c$ 取足够大的 $X$，$c_f'>0$。右侧趋零，和现有均方定理相容。这里固定的是 $w$，而非每个目标重新选一个正集。将权换成 $D_{t_j} f$ 并补齐 $X\le m<t_j$ 的代价按第 4 节为 $O(X^{-1/8})$。这给出了一个可检验的必要条件，没有证明这种抵消不可能。

**避免循环。** 若试图仅靠 (T) 与 (R) 直接压小 (11) 的左边，先注意其补集正项已由 (R) 给出下界，故该压小本身需要新的算术输入。将补集简单改写成全体减正集无法产生节省。

## 8　特征扭转的准确范围

inputs/03_new_lemma_or_obstruction.md 式 (7) 要求 $R=n^4$、模 $R$ 本原 $\lambda$、$d\mid\operatorname{rad}(n)$、$q\le2\sqrt H$、每一模 $q$ 特征 $\chi$ 和所有 $D\ge1$，归一化的单位群 Fourier 变换在 $|\beta|\le D/H$ 上的平方积分 $\ll_\epsilon H^\epsilon D$。这里本原性保证与小导子特征相乘仍非主。第 6 节的 (9) 只处理小翻号部分、对数幂模数以及各自的主弧。它不是该逐特征界。

(W) 排除的是 inputs/multiplicative_transfer.md 第 5 节**指定的稀疏翻号块**，各块来自中心 Goldbach 表示且满足 $H_{i+1}\ge H_i^4$。即便该构造通过原式 (7)，也仍然通不过窗口检验。本文未判定它单独是否满足 (7)，并未排除不同尺度密集分布的乘性翻号、非乘性代理或真实序列的孤立异常。对一般翻号集，(7) 前面的旧块倒数质量上界可能不够强，不能照搬。

## 9　独立复审建议

* 对 (5) 检查任意权次弧、单侧傅里叶反演的零端、$Q^2/J$ 损失是否确已消除、完整周期局部因子。
* 对 (R) 检查 $p=2,3,7$、光滑尾正交、96 次矩 Rankin 权重与 $Q^{192}/X$、有界约数权对例外集的损失。先独立裁决 (R) 和 (10)，不必等待代理检验。
* 对 (W) 检查当前块与此前块的交集、(8) 的 $L^1$ 对数积分、(9) 的 GRH 对删因子的统一性、冻结及 $S$ 的方向。分别给 (11) 和一般代理问题标记。
* 同包 check.py 已运行，使用精确有理数比较完整周期平均、局部正性、有限尾部均方和翻号展开。不能作为渐近证明。未做独立同行审查，未作 Lean 编译，未向平台提交。

背景检索包括 [Aquila 2611.01316v2](https://hexagonmath.org/2611.01316v2)、[Goldbach 研究台](https://www.goldbach.tech/) 与 [固定目标公开研究](https://github.com/AndrewHoSMU/Goldbach)。未导入任何新预印本定理。没有穷尽优先权检索。此前各稿的证明状态按各自范围保留，不以本稿追认。
