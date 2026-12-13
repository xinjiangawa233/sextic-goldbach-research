# 六次幂短窗口均方对乘性翻号的约束

2026-12-13 · 条件性纸面候选，待独立复审。未作 Lean 验证，不占用节点编号。

## 1　主张及边界

设 $s$ 为固定实乘性函数，$s(1)=1, |s(m)|=\mu^2(m)$。令 $E=\{p:s(p)=1\}$ 仅含素数，$E(x)$ 为其计数。以下始终假设
$$
 \forall\,0<a<1,\qquad \sum_{p\in E,\ x^a\le p\le x}1/p=o(1). \tag{H}
$$
例如 $\sum_{p\in E}1/p<\infty$ 或 $E(x)=o(x/\log x)$ 均足够。允许任意尺度交叠，未要求分块或独立性。用 N115 的固定 N27 剖面
$$
 f(u)=(1/2-u-g(u))\mathbf1_{u<1/2},\quad
 D_Xf(m)=\sum_{d\mid m}\mu(d)f(\log d/\log X),\qquad
 C_t(s)=\frac{\log t}{tS(t)}\sum_{1<m<t}\Lambda(t-m)s(m)D_tf(m).
$$
内部 $\mu(d)$ 保持真实值。$S(t)$ 为 Goldbach 奇异级数，$1\ll S(t)\ll\log\log(3t)$。

置 $X=2N^6,L=\log X,P=L^{1280},Q=P^6,J=\lceil P^8\rceil,t_j=2(N+j)^6$。假定 Dirichlet GRH，使用 inputs/sextic_discrete.md 的 (1)、(4) 与真实 $\mu$ 的 (T)，以及 inputs/sextic_return.md 第 2 节的傅里叶计算。前一轮独立复审见 inputs/return_independent_review.md。本稿中的条件平均、翻号展开和更新方程均需重新审查。

**候选定理。** 如果所有充分大整数 $N$ 都满足
$$
 \frac1J\sum_{j\le J}|C_{t_j}(s)|^2\ll L^{-12}, \tag{T_s}
$$
则
$$
 \boxed{E(x)=o(x/\log^2 x).} \tag{1}
$$
若另继承 N20 的固定剖面尾部 (A)，则由 inputs/multiplicative_transfer.md 第 2 节（下文也说明）得
$$
 C_{2n^6}(s)-C_{2n^6}(\mu)=o(1). \tag{2}
$$
由此排除的是相对于真实 $\mu$ 的额外常量尖峰。若真实序列本身有孤立异常，则 (2) 允许共同异常。没有得出 N116 或逐点 Goldbach。无需假设代理通过高导子逐特征检验。

## 2　条件平均把局部偏差化为互素限制

写 $y=(\log L)/100$，$W=\prod_{p\le y}p\le L^{1/20}$（由素数定理），$V_W=W/\varphi(W)$。只平均 $1\le j\le J$ 中 $W\mid N+j$ 的项，记 $\mathbb E_W$。定义
$$
 b_m=(s(m)-\mu(m))D_X f(m),\qquad 1<m<X.
$$
由 (T_s)、(T) 和 Cauchy，条件平均的损失至多 $O(\sqrt W)$。将 $D_{t_j}$ 换回 $D_X$ 并截至 $m<X$，因 $t_j-X\ll X^{5/6}J$、$f$ Lipschitz、$\tau(m)=X^{o(1)}$ 为上界，总误差 $O(X^{7/8})$。所以
$$
 \mathbb E_W\sum_{1<m<X}b_m\Lambda(t_j-m)\ll X L^{-7}\sqrt W\log L. \tag{3}
$$
本文对带符号量使用 $\ll$ 一律指绝对值上界。

对素数 $p$ 定义随 $X$ 变化的因子
$$
 g_p(m)=\frac{1-\rho_p(m)}{p-1},\quad
 \rho_p(m)=
 \begin{cases}
 p\mathbf1_{p\mid m}&p\mid W,\\
 \#\{u\bmod p:2u^6\equiv m\bmod p\}&p\nmid W .
 \end{cases}
$$
置 $K(m)=\sum_{q\le Q,\ q\ {\rm sf}}\prod_{p\mid q}g_p(m)$，sf 表示平方自由，空积为 1。我们有
$$
 \sum_{1<m<X} b_m K(m)=O(XL^{-6}). \tag{4}
$$
核对条件平均的改动如下。离散稿 (4) 只在全窗口上使用，再用 Cauchy 限制到上述子集，次弧平均误差 $\ll X\sqrt W(L^{-15/2}+L^{3/2}P^{-1/4})$。主弧替换及单边反演误差在回返稿 (5) 的证明中逐个 $j$ 成立，对 $|b_m|\ll\tau(m)$ 不变。特别地近端项 $\ll XL^{3/2}(\log(2Q))^{9/2}Q^{-1/4}$，无端点主项。余下是
$\sum_m b_m\sum_{q\le Q}\mu(q)c_q(t_j-m)/\varphi(q)$，其中 $c_q$ 为 Ramanujan 和。写 $N+j=Wk$，$k$ 连续遍历长度 $J/W+O(1)$ 的区间。以 $q$ 作周期，哪怕不是最小周期也有效。平方自由 $q$ 的完整平均由 CRT 给出上述乘积。余段对每个 $m$ 的误差不超过 $O(qW/J)$ 乘完整周期的绝对平均。对每个 $k$，
$$
 \sum_{1<m<X}|b_m|\,|c_q(2(Wk)^6-m)|/\varphi(q)
 \ll XL\tau(q)^2/\varphi(q)
$$
由旧稿第 2 节的单类约数计数得，毋须 $(W,q)=1$。故总误差 $\ll XL(WQ/J)\log^4(2Q)$。和 (3) 合并即得 (4)。

### 2.1　去掉剩余局部因子

对除 $O(XL^{-100})$ 个以外的 $m<X$，一致有
$$
 K(m)=V_W\mathbf1_{(m,W)=1}(1+o(1))+O(L^{-20}).
 \tag{5}
$$
而对全部 $m$，$|K(m)|\le 2^{\pi(y)}(\log(2Q))^5 O(1)=L^{o(1)}$。注意小素数的局部因子不是旧稿中一般的六次根因子。

证明。先将 $K$ 换成 $\prod_{p\le Q}(1+g_p)$。所有局部变量在均匀剩余类上均值为零，$|g_p|\le1$；对 $p\mid W$ 有 $\mathbb E g_p^2=1/(p-1)$，其余为 $O(p^{-2})$。乘积中次数超过 $D=\lceil 2000\log L\rceil$ 的项总绝对值一致 $\ll L^{-200}$，因为 $\sum_{p\le Q}|g_p|\le\pi(y)+O(\log\log Q)=o(\log L)$，应用指数级数尾界。$q\le Q$ 项的次数最终小于 $D$，由 $2^{\omega(q)}\le q$ 的粗界未必足够，使用 $\omega(q)!\le q$ 即可。保留次数中 $q>Q$ 的部分，平方平均按每对模数换成整周期，误差 $O(Q^{4D}/X)=X^{-1+o(1)}$。不同 $q$ 正交，均方至多
$$
 Q^{-1/2}\prod_{p\le Q}(1+\sqrt p\,\mathbb E g_p^2)
 \le Q^{-1/2}\exp(O(\sqrt y)).
$$
由 Chebyshev，除上述规模的例外外差为 $O(L^{-20})$。

小素数的完整乘积为 $V_W\mathbf1_{(m,W)=1}$。取 $z=y(\log y)^6$，$y<p\le z$ 上的偏差绝对和由 Mertens 估计为 $o(1)$。对 $p>z$，在独立均匀剩余类模型中，$Z=\sum_{z<p\le Q}g_p$ 的 $2k$ 阶矩至多 $(C k/z)^k$，其中 $k=\lceil\log L\rceil$。这是 Hoeffding 界积分的直接结果，因为各项中心化、绝对值 $\le 5/(p-1)$ 且平方界之和 $\ll1/z$。对 $m<X$ 的实际平均展开 $2k$ 次，CRT 逐项替换，误差 $\ll Q^{4k}/X$。在阈值 $1/\log y$ 用 Markov，例外比例至多
$$
 (C k(\log y)^2/z)^k+X^{-1+o(1)}\ll L^{-100}.
$$
因 $\sum_{p>z}|g_p|^2\ll1/z$，剩余乘积为 $1+o(1)$。这证明 (5)。这里的 $o(1)$ 没有给任意对数幂节省，因此稍后只对已经控制了绝对质量的部分使用它。

## 3　只保留一个大翻号素数

定义增长上包络
$$
 R(L)=\max\left(1,\sup_{2\le v\le L}v^2e^{-v}E(e^v)\right),\qquad
 R(L)\ll L
$$
（素数计数上界）。令 $\delta=1/100$。展开
$$
 b_m=\mu(m)D_X f(m)\!
 \sum_{\substack{r\mid m,\ r>1,\ r\ {\rm sf}\\p\mid r\Rightarrow p\in E}}(-2)^{\omega(r)} .
$$
分三类：$r\le X^\delta$，$r>X^\delta$ 为素数，及 $r>X^\delta$ 为合数。

**小项。** 小项与 $K$ 的内积为 $O(X^{0.8})$。事实上对每个 $q\le Q$ 和每个模 $q$ 的类，展开 $d\le X^{0.4999}$ 的除数和，取 $l=[r,d]$，写 $m=lk$。非平方自由的 $l$ 不贡献；否则 $(k,l)=1$ 且 $k$ 受一个剩余类限制（或无解）。离散稿第 5 节的 GRH 估计给内和 $\ll X^\epsilon\sqrt{X/l}$，非单位类先按与模数的最大公因子拆出，删去 $l$ 的素因子代价为任意小幂。对 $d,r$ 求和用 $l\ge d$，再对模数和类粗求和，得 $X^{(1+0.4999)/2+\delta+o(1)}$。这里直接使用周期性，无须对小项作 (5) 替换。

### 3.1　傅里叶绝对质量引理

将 $f$ 向负半轴作固定紧支撑延拓，使二阶导数有界变差。用 $f(u)=\int \widehat f(v)e^{ivu}dv/(2\pi)$，则 $|\widehat f(v)|\ll(1+|v|)^{-3}$。记
$$
 F_v(k)=\prod_{p\mid k}|1-p^{iv/L}|,\quad j_E(k)=\#\{p\mid k:p\in E\}.
$$
对任意固定 $B\ge1$，
$$
 \int_{\mathbb R} |\widehat f(v)|\sum_{k\le X}
 \frac{\mu^2(k) B^{j_E(k)} F_v(k)}k\,dv=O_{B,E,f}(1). \tag{6}
$$
在和内再要求 $j_E(k)\ge1$，结果为 $o(1)$。改成要求 $k$ 有一个不超过 $y$ 的素因子，也为 $o(1)$。以下验证一致可积性。

平方自由数上 Euler 积上界为
$$
 \exp\left(\sum_{p\le X}\frac{|1-p^{iv/L}|}{p}
 +(B-1)\sum_{p\le X,\ p\in E}\frac{|1-p^{iv/L}|}{p}\right).
$$
第二个和对固定 $v$ 趋零（在 $X^a$ 切分，下面 $\ll |v|a$，上面用 (H)）。且对任意 $\epsilon>0$ 一致 $\ll_{\epsilon,E}1+\epsilon\log(2+|v|)$，这里对数项系数可任意小。具体地，在 $X^{1/(1+|v|)}$ 以下用线性界得 $O(1)$，以上按 $\log p$ 每次减半分割。每段起点充分大时由 (H) 其倒数和任意小，其余由固定常数控制。要求 $p\le y$ 的限制对固定 $v$ 也给 $\ll |v|\log y/L$。在受限和中标出一个所需素数，固定 $v$ 的贡献趋零。

第一个和在 $|v|\le L^{1/2}$ 时至多 $(4/\pi)\log(2+|v|)+O(1)$。在 $L^{1/2}<|v|\le L^2$ 时，允许再加 $O(\log\log L)$。为核对，令 $U=(\log L)^4$，用经典素数定理带 $O(xe^{-c\sqrt{\log x}})$ 余项，将 $\log p>U$ 的和换成
$\int_U^L |1-e^{ivu/L}|du/u$，分部求和误差为 $O(1)$，因为被积振荡因子的 Lipschitz 常数至多 $L$。周期函数 $|1-e^{it}|$ 均值为 $4/\pi$，去均值原函数有界，积分从零开始至 $|v|$ 得上述主界。小素数段在第一范围为 $O(|v|U/L)$，在第二范围用 $2\sum_{p\le e^U}1/p=O(\log\log L)$。对 $|v|>L^2$ 用第一个和 $\le2\log L+O(1)$，第二个和为 $o(\log L)$（同样按 $\log p$ 减半）。故第一范围有可积支配，第二范围尾由 $4/\pi<2$ 吸收任意固定的 $(\log L)^C$，最后尾为 $O(L^{-2+o(1)})$。得到 (6) 及两个受限版本。

### 3.2　最大素因子计费

对大 $r$ 取 $j=\omega(r)$、$p=P^+(r)$、$m=pk$。因 $m$ 平方自由，$p\nmid k$。固定 $k,j$ 时 $p>X^{\delta/j}$，$p\le X/k$，故只要非空，候选个数
$$
 \le E(X/k)\ll_\delta R(L)\,j^2 X/(kL^2).
$$
若 $\log(X/k)<2$ 则调整绝对常数亦成立。$r/p$ 有至多 $\binom{j_E(k)}{j-1}$ 种。由 $|D_X f(pk)|\le\int 2|\widehat f(v)|F_v(k)dv/(2\pi)$ 和
$\sum_{j\ge1}2^jj^2\binom{h}{j-1}\ll 10^h$，大项的绝对质量为 $O(R(L)X/L^2)$；大合数项至少需要一个 $E$ 中的素因子整除 $k$，故为 $o(R(L)X/L^2)$。大素数项中 $(m,W)>1$ 的绝对质量也为 $o(R(L)X/L^2)$。

现在对所有大项用 (5)。例外集上原展开的绝对系数受 $O_f(\tau(m)^3)$ 控制，$\sum_{m\le X}\tau(m)^6\ll XL^{63}$，故 Cauchy 后即使乘 $L^{o(1)}$ 也可忽略。由 (4)，除以 $V_W$ 得
$$
 2\sum_{p\in E,\ X^\delta<p<X}\ 
 \sum_{k<X/p,\ (k,p)=1}\mu(k)D_X f(pk)
 =o(R(L)X/L^2). \tag{7}
$$
符号为正，因为 $\mu(pk)=-\mu(k)$。这是压掉多尺度交叉项的关键一步。端点 $m=X$ 始终不取。

## 4　单素数项的符号及主系数

令 $u=\log p/L,\ Y=X/p$。当 $p>X^\delta$ 且 $Y\ge \exp(\sqrt L)$ 时，有一致渐近
$$
 \sum_{1<k<Y,\ (k,p)=1}\mu(k)D_X f(pk)
   =\frac YL f'(1-u)+o(Y/L). \tag{8}
$$
特别注意：这是复合倍数部分，不含单独的 $k=1$。后者保留到下一步。

### 4.1　验证 (8)

令 $h_v(k)=\mu(k)\prod_{r\mid k,\ r\ {\rm prime}}(1-r^{iv/L})$，$\theta=v/L$。先去掉 $(k,p)=1$ 的限制，但仅在将 $D_X f(pk)$ 写成 $D_X f(k)-D_X(f(\cdot+u))(k)$ 之后。增加的倍数项按 $O(\sum_{p\mid k,k<Y}\tau(k))\ll Y(1+\log Y)/p$ 计，足够小。所需傅里叶表达由 $\widehat f(v)(1-e^{ivu})$ 对 $h_v$ 加权。

其 Dirichlet 级数为
$$
 \sum_{k\ge1} h_v(k)k^{-z}
 =\frac{\zeta(z-i\theta)}{\zeta(z)}\,R_\theta(z),
\qquad
 R_\theta(z)=\prod_r\left(1-
 \frac{(r^{i\theta}-1)r^{i\theta}r^{-2z}}{1-r^{-z}}\right).
$$
由局部乘法直接检验，乘积在 $\Re z\ge3/4$ 绝对有界。$\theta=0$ 时理解为消去极点。对 $|v|\le L^2$，在 RH 下
$$
 \sum_{k<Y}h_v(k)=Y^{1+i\theta}a(\theta)+O(Y^{0.95}),\qquad
 a(\theta)=\frac{R_\theta(1+i\theta)}
 {(1+i\theta)\zeta(1+i\theta)}. \tag{9}
$$
这里 $a(0)=0$。给出移线细节以固定一致性。取光滑截断，等于 1 于 $[0,1]$，在 $1+Y^{-1/10}$ 后为零，中间单调过渡，第 $j$ 阶导数 $O_j(Y^{j/10})$。替代硬截点的误差为 $O(Y^{0.9+o(1)})$，包含可能的整数端点。Mellin 变换在 $3/4\le\sigma\le2$ 上为
$O_B((1+|t|)^{-1}(1+|t|Y^{-1/10})^{-B})$，由分部积分可得。由 2 移至 $3/4$ 时仅取 $1+i\theta$ 的留数，$1/\zeta$ 在 1 为零。所选直线上 $\zeta$ 与倒数在 RH 下满足任意小幂界，见同包 03 第 2.1 节的去极点版本；$|\theta|\le L\le(\log Y)^2$。故新直线贡献 $\ll_\epsilon Y^{3/4+\epsilon}$。水平边在高度趋于无穷时消失。留数处的截断变换与 $1/(1+i\theta)$ 相差 $O(Y^{-1/10})$，乘 $\zeta(1+i\theta)^{-1}$ 的代价至多 $O_\epsilon((1+|\theta|)^\epsilon)$。以上足以给出 (9)。

在 $|\theta|\le1$，$R_\theta(1+i\theta)=1+O(|\theta|)$，由 $\sum_r(\log r)/r^2<\infty$。故 $a(\theta)=i\theta+O(\theta^2)$。在 $|\theta|\ge1$，$a(\theta)\ll1$。将 (9) 代入傅里叶积分。$|v|\le L$ 上二阶误差 $\ll Y\log(2L)/L^2$，$L<|v|\le L^2$ 上用 $1+|v|/L$ 控制误差，积分为 $O(Y/L^2)$。$|v|>L^2$ 上原和用 $\sum_{k<Y}\tau(k)\ll YL$，误差 $O(Y/L^3)$，线性主项尾同样可忽略。去掉 $k=1$ 的成本 $O_f(1)$。因此主项为
$$
 \frac YL\int \widehat f(v)\,(iv)(1-e^{ivu})e^{iv(1-u)}\frac{dv}{2\pi}
 =\frac YL\{f'(1-u)-f'(1)\}=\frac YL f'(1-u).
$$
注意这里 $f'(1)=0$ 用于全整数求和。没有将其直接移用于反射素数行。

### 4.2　端点与汇总

式 (8) 的误差可求和，因为
$$
 \sum_{X^\delta<p\le X,\ p\in E}1/p\ll_\delta R(L)/L
$$
由计数包络分部求和得到。对 $Y<\exp(\sqrt L)$ 的 $k>1$ 部分，直接交换 $p,k$ 顺序。每个 $k$ 候选至多 $O(R(L)X/(kL^2))$。此处也可用仿射段 $D_X f(pk)=\Lambda(k)/L$，因为 $p>X\exp(-\sqrt L)$，$k<\exp(\sqrt L)$，最终 $p>k$。由 $\sum_{k\le e^{\sqrt L}}\Lambda(k)/k\ll\sqrt L$，总量 $\ll R(L)X/L^{5/2}$。在这段补回 (8) 的主项同样代价，由分部求和得 $\sum_{p\in E,\ X e^{-\sqrt L}<p\le X}1/p\ll R(L)L^{-3/2}$。

单独的 $k=1$ 项满足 $2D_X f(p)=1$ 当 $p\ge X^{1/2}$，较小素数按 $O(\sqrt X)$ 处理。故 (7) 成为
$$
 E(X)=\frac XL\sum_{p\le X,\ p\in E}\frac{\kappa(\log p/L)}p
       +o(R(L)X/L^2),\qquad
 \kappa(u)=-2 f'(1-u).\tag{10}
$$
由于 $\kappa=0$ 于 $u\le0.5001$，可补全下限。核非负。具体地，由 inputs/02_arithmetic_reduction.md 第 5.2 节，置 $x=1/2-t$，$e(x)=g(1/2-x)$。$f'(t)=-1+e'(x)$ 于左半边，$e'$ 在横坐标 $0,0.0001,0.0006,0.005325,0.009375$ 的值依次是 $1,1,-1/20,-1/20,0$，各段之间线性，之后为零。于是 $0\le\kappa\le 21/10$，$\kappa=2$ 于 $[163/320,1]$。这是本论证用到 N27 具体形状之处。

## 5　更新方程与刚性

记 $F(v)=E(e^v)$，$H(v)=v^2 e^{-v}F(v)$，只用 $v\ge2$。对 (10) 的和作 Stieltjes 分部积分，端点贡献在乘 $L$ 后为 $O(R(L)/L)$，$\kappa'$ 项也为 $O(R(L)/L)$，因 $\kappa$ 是 Lipschitz 且支撑远离零。因此
$$
 H(L)=\int_{1/2}^1\frac{\kappa(u)}{u^2}H(uL)\,du+o(R(L)). \tag{11}
$$
式 (11) 先在 $L=\log(2N^6)$ 上成立。对任意实 $L$ 取紧邻的较小网格点 $L_0$，相距 $O(e^{-L/6})$。区间内整数总数给出 $|H(v)-H(w)|\ll L^2(|v-w|+e^{-\min(v,w)})$，用于 $v,w$ 分别为 $uL,uL_0$，$1/2\le u\le1$。且 $R(L_0)\le R(L)$。故 (11) 对一切充分大实 $L$ 成立。

换元 $t=\log L$，$h(t)=H(e^t)$，$M(t)=R(e^t)$，$K(v)=e^v\kappa(e^{-v})\mathbf1_{[0,\log2]}(v)$。于是
$$
 h(t)=\int_0^{\log2} K(v)h(t-v)\,dv+o(M(t)),\quad
 0\le h(t)\le M(t)=O(e^t).
$$
重要的是核在略强于增长上限的指数上仍有增益。取 $b=5/4,\ c=3/2$，则
$$
 m_c=\int K(v)e^{-cv}dv
 =\int_{1/2}^1\kappa(u)u^{-1/2}du
 \ge4(1-\sqrt{163/320})>1. \tag{12}
$$

假设 $h$ 不趋零。选 $t_i\to\infty$ 使 $h(t_i)\ge c_0 M(t_i)$，其中 $c_0>0$ 固定。若上包络无界，取历史新高；若有界，由正的上极限取子列。由于 $h(t)e^{-bt}\to0$，可取 $s_i\ge t_i$ 使 $h(s_i)e^{-bs_i}$ 至少为 $[t_i,\infty)$ 上确界的一半。于是 $h(s_i)\ge c_0/2$，且
$$
 h_i(x):=\frac{h(s_i+x)}{h(s_i)}\le
 \begin{cases}
 \max(2,2/c_0)& x\le0,\\
 2e^{bx}&x\ge0 .
 \end{cases}
$$
对早于定义域的点约定零。第一界分别用 $s_i+x<t_i$ 时的历史包络，以及 $s_i+x\ge t_i$ 时的折扣确界。故 $M(s_i+x)/h(s_i)$ 在每个固定紧区间一致有界，归一化后误差局部一致趋零。

卷积 $K*h_i$ 局部一致有界且等度连续，由 $K$ 的 $L^1$ 平移连续性得到。取对角子列局部一致收敛，利用误差知 $h_i$ 也局部一致收敛至连续非负的 $h_*$。原函数可有跳跃，紧性应用于卷积。极限满足 $h_*(0)=1,\ h_*=K*h_*$。但是
$$
 0<I=\int_0^\infty e^{-cx} h_*(x)\,dx<\infty,\qquad
 I=\int K(v)e^{-cv}\int_{-v}^\infty e^{-cu}h_*(u)\,du\,dv
 \ge m_c I>I .
$$
这与 (12) 矛盾。故 $h\to0$，即 (1)。此步处理了不规则的孤立跳跃，未假设翻号素数具有光滑密度。

## 6　对真实问题的含义

为得 (2)，也可直接使用 inputs/multiplicative_transfer.md 的第 2 节。在 N20 固定绝对尾 (A) 下，先删有小素因子的 $m$，然后对复合的粗糙 $m$ 写成 $pk$，其中 $p\in E$，并用二类上界筛。每个固定 $\rho$ 的归一化误差为 $O_{\rho,f}(\sum_{p\in E,H^\rho<p\le H^{1-\rho}}1/p)+o(1)$，由 (H) 趋零。再让 $\rho\downarrow0$。素数项只剩 $O(L^2 E(H)/(HS(H)))=o(1)$。这说明两类条件合在一起可以排除代理自己制造的常量偏差。

若 $s=\mu$，则 $E$ 为空，(10)–(12) 不提供关于真实 $C_H(\mu)$ 的新上界。故本稿没有解决逐点问题。若一个乘性代理通过窗口均方且有额外常量偏差，则必须违反 (H)，即在某个固定幂次区间上保存非消失的翻号素数倒数质量。未知高导子特征检验能否排除这种情况。还没有证明通过窗口均方的必要条件 (1) 足以保证通过全部窗口检验。

## 7　审稿建议与资料

建议分别审核以下四项，逐项给 PASS、FAIL 或 NEEDS-VERIFICATION。

1. 条件化 (3)–(5)。尤其检查 $W$ 对余段、正交、96 次以上可变矩和小素数局部因子的影响。
2. (6)–(7)。检查任意慢速的 (H) 是否足够，最大素因子计费是否遗漏重数、阈值及例外集。
3. (8)–(10)。重新推导留数符号、$k=1$ 的归属、$Y$ 很小时的代价和 $\kappa$。
4. (11)–(12)。检查离散到连续、包络、折扣选点和极限。若只能证明较强假设下的版本，请明确给出所需假设。

已核对上轮独立复审正文及 SHA-256、项目 N115/N116、离散稿与乘性迁移稿。检索近 60 日 [Goldbach 研究台](https://www.goldbach.tech/) 与 [Aquila 例外集 v2](https://hexagonmath.org/2611.01316v2) 等，仅用作背景，未引入新预印本假设，不主张优先权。有限脚本只核查精确代数，不是渐近证明。
