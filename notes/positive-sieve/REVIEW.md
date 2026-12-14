# Scoped review record (2026-12-14)

Excerpts of two separate adversarial AI paper reviews of the research drafts. The reviews are not human peer review or Lean certification. Original unrelated parallel research and archive migration sections are omitted. The published positive reduction incorporates the correction about the sufficient threshold. The other two notes update their status to reflect these reviews.

## Review 12:55:04 — positive reduction

## 1. `sextic_positive.md`

### 1.1 主要论证

对 `C_u={n: n composite, P^-(n)>H^(1/u)}`，固定 u=8,9。稿件把每个固定因子数 k 的数拆成一个素数槽 p 和其余 k−1 个素数的乘积槽 y；去掉重复素因子后，第二槽系数至多 `(k−1)!`。两槽长度至少 `H^(1/u)`，乘积不超过 H。

分布误差的主估计为

`L^2 sqrt(XY) (sqrt(XY)/V + sqrt(X) + sqrt(Y) + V)`

（V 为原始导子尺度）。在 `XY<=H`、`X,Y>=H^(1/u)`、`V<=H^(1/2-delta)` 下，第一项由 `V>=L^B` 给出任意对数节省，末项至多 `H^(1-delta)`，中间两项至多 `H^(1-1/(2u))`。小导子由 Siegel–Walfisz 控制；素数槽与 k' 的互素条件只需删除至多 `omega(k')=O(L)` 个素数。非单位主字符项按 `p|d` 求和为 `H^(1-1/u+o(1))`，足以忽略。该分解与参数预算一致。

一维线性筛的局部密度是 `1/(p-1)`（p 不整除 H），p|H 时无禁类。筛积

`prod_(p<=z,p∤H) (1-1/(p-1)) = (1+o(1)) S e^(-gamma)/log z`

与文中 S 的定义一致。令 `delta->0` 后，所得两侧估计给出

`[P,P] >= Z - (c8 U9 - V8) + o(1)`,

`Z >= c8 V9 - U8 + o(1)`.

### 1.2 数值证书复跑

`certificate.py` 已实际复跑，所有断言通过。区间运算使用整数向下/向上取整，递推的被积函数单调性足以保证每个小区间的矩形上下界；不是把浮点数直接当作证书。

复跑得到：

- `c8 U9 - V8` 位于 `[13.3635987449, 13.3638882079]`；
- `c8 V9 - U8` 位于 `[12.9424899593, 12.9427820545]`；
- `c8 c9` 位于 `[14.1520979773, 14.1523718241]`。

**需修订一个易误读的数值表述：** `0.9443...` 是要证明 `Z/(c8 c9)` 达到的充分阈值（来自 `(c8 U9-V8)/(c8 c9)`），不是目前由 `Z>=c8V9-U8` 得到的下界。当前实际比值只在约 `[0.9145103,0.9145487]`。因此当前差距约 `13.36389-12.94249=0.42140`，稿件后文已承认该差距，建议把 §1 的“也可取 liminf Z/(c8c9)>=0.9444”改成“充分条件也可写为……”。

### 1.3 裁决

**PASS-PAPER。** 这是一条有效的定量线性筛下界，但没有证明 `Z>=13.364`，也没有证明 `[P,P]>0`。它是正性基线，不是 Goldbach 结果。

---


## Review 13:12:47 — shell and continuum models

## 4. N153 正权壳层及 N154 连续障碍
继承已审 positive 的源序列分布，C9 与 C8 相同方法（固定层数，H^(1/9) 下界）成立。对 B=C9\C8 的最小素因子唯一标记，筛余商时 p 局部密度 1/p，q∤pH 时 1/(q−1)；删除 p|H 后余项聚合每模数至多9种标记，固定除数权以任意对数节省插值。参数 s=log(D/p)/log p；换元 v=1/x 与线性筛 DDE 给 J-=U9−U8,J+=V9−V8。原有理区间与21个断言复跑一致。矩阵非负且全部指定约束成立，PP=0，Z=T，故仅这些信息不能降低充分阈值；不是实际反例。连续模型 d=δP+dc，v=δP−1_(2,4]dc/C, C=c(4)∈(1,2)，M=d⊗d−v⊗v 具有非负密度 1−k(x)k(y)。u≤4 粗行在[0,3]，V=0,U=4；2<t≤4 的壳层条件密度≤1+1/C<2≤4/(t−2)，下界零。t>4 对普通整数最小素因子筛的区间平均，取 H 后 δ→0，再缩小固定区间，Buchstab 连续导数给点态上下界；u≥4 用普通整数粗数筛验证 V≤w≤U。u≥4 时 v(R_u)=0。所有正测试通过积分，PP=0。精确密度仍不足，只限该指定松弛，不能推出任何真实算术的无素数对或额外 GRH 障碍。F(s) 在 0<s<1 的式子是上界函数的延拓，实际一维筛可先筛到其水平以获取该上界。


The original reports record rerunning the positive directed-rounding certificate and N153 marked-shell check; their assertions passed. This is a finite numerical check, not certification of the analytic sieve inputs.
