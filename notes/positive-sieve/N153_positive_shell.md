# N153 — Positive composite-pair route: marked shell bounds and sharpness of the current information

2026-12-14. PASS-PAPER for the marked-shell estimate, using the classical inputs and the reviewed source-distribution argument in `sextic_positive.md`; PASS-MODEL for the finite matrix obstruction (separate adversarial AI paper review, not human peer review or Lean certification). No new Goldbach lower bound. See REVIEW.md and check.py.

## 1. Frozen notation

For even H, L=log H, S the binary singular series, [A,B] denotes ordered pairs x+y=H with x in A,y in B, multiplied by L^2/(SH). Symmetric by reflection. P primes, C_u composite integers with all prime factors >H^(1/u), R_u=P union C_u up to negligible small primes. c_u=u omega(u)-1, U_u=u exp(-gamma) F(u/2), V_u=u exp(-gamma) f(u/2), where omega is Buchstab and F,f the classical dimension-one sieve functions. A=C_8, B=C_9\C_8, a=c_8, b=c_9-c_8. Z=[C_8,C_9]=[A,A]+[A,B]. All comparisons below are asymptotic as H tends to infinity (or inequalities for limiting values); no assumption that an individual pair count converges.

The positive note gives V_8 <= [P,R_8]+o(1), [A,R_9]<=a U_9+o(1), and hence [P,P]>=Z-T+o(1), T=a U_9-V_8. Its direct lower estimate is Z>=a V_9-U_8+o(1). We retain the true pair normalization and do not substitute a probability product for actual arithmetic.

## 2. New actual arithmetic estimate on the shell B

For X=P,A,B, or C_9 (and any fixed nonnegative linear combination), let c_X be its density coefficient (1,a,b,c_9 respectively). Then

    c_X (U_9-U_8)+o(1) <= [X,B] <= c_X (V_9-V_8)+o(1).       (S)

In particular [C_8,C_9\\C_8] lies between approximately 1.73530 and 2.18753. The separate old upper/lower sieve comparisons give only a(V_9-U_8) <= [A,B] <= a(U_9-V_8), approximately 1.5086 and 2.4142. The new interval is strictly narrower on both sides.

Proof: use the source distribution (3) of sextic_positive for P,C_8, and also C_9. The proof there works for C_9 by listing 2,...,8 ordered prime factors instead of 2,...,7, each >H^(1/9). In the rectangular partition / large sieve argument, both grouped variables are >=H^(1/9) and their product <=H, the number of boxes remains a fixed log power, and repeated-factor and nonunit deletions have power savings (H^(8/9+o(1)) instead of H^(7/8+o(1))). The large sieve terms for a box with upper sizes X_1,X_2 are bounded by sqrt(X_1 X_2) times (sqrt(X_1 X_2)/V + sqrt(X_1)+sqrt(X_2)+V) times logs, with V<=H^(1/2-delta); middle terms are O(H^(1-1/18)) and small conductor via Siegel-Walfisz on the prime slot works unchanged. Thus for every fixed K the summed absolute errors over d<=D=H^(1/2-delta), (d,H)=1, are O(H L^-K). Subtract C_8 from C_9 to obtain B's identical property. Remove from the source integers having a common prime with H before applying these estimates; these have at most H^(8/9+o(1)) elements and cost H^(8/9+o(1)) even after multiplying by tau(H-x) for progression errors. Exact source size is (c_X+o(1))H/L, by Buchstab or PNT; for a difference use the difference of the two sizes. No new assertion of beyond-half distribution.

B consists precisely of composite y with least prime factor p in (H^(1/9),H^(1/8)]. The total number of y in this range that have a repeated smallest prime is <=H sum_{p>H^(1/9)}p^-2=O(H^(8/9)); y=p (if introduced below) contributes at most H^(1/8). Delete these, all with negligible normalized cost. Now uniquely mark p and sieve the quotient k=(H-x)/p so that P^-(k)>p. The conditions x in X and p|H-x define a one-dimensional sequence. It is empty for p|H after the source unit deletion. For p not dividing H, the local density for q in the quotient sieve is phi(p)/phi(pq): q=p has density 1/p, q|H has density zero, all other primes have 1/(q-1). Squarefree d densities are phi(p)/phi(pd) with the forbidden p|H factors excluded. The p-local factor changes the usual sieve product by 1+O(1/p) uniformly. By Mertens and the convergent local correction, as in sextic_positive §4, the product at p is (1+o(1)) S exp(-gamma)/log p uniformly over this macro interval; the singular factors from primes dividing H above p have relative error O(L/p). The main sequence size is |X|/phi(p). Use the linear upper and lower sieve with level D/p, D=H^(1/2-delta). The sieve parameter s_p=log(D/p)/log p is in a fixed compact interval in (2,infinity) for fixed small delta. Each remainder is the original progression error E_X(pd) for a unit class. Summing over all p and d, each modulus pd<=D has at most 9 possible marked p (since p>H^(1/9)); the fixed divisor weights, if present in the chosen sieve remainder, are absorbed by the arbitrary-log source estimate with fixed divisor-moment interpolation exactly as in the source note. All error terms are o(SH/L^2). The linear sieve asymptotic remainder in the main term is uniform: s_p is compact, p is a fixed positive power, and the dimension condition holds uniformly (removing primes dividing H only decreases the upper dimension product).

After multiplying by L^2/(SH), sum over p and use partial summation / Mertens to get lower and upper factors

    J_delta^- = exp(-gamma) integral_{1/9}^{1/8} f((1/2-delta-x)/x) dx/x^2,
    J_delta^+ = exp(-gamma) integral_{1/9}^{1/8} F((1/2-delta-x)/x) dx/x^2.

Omitting p|H affects the integral by o(1) (sum 1/p <= L H^-1/9). First H tends to infinity, then delta down to zero. The change of variable v=1/x gives J^- = exp(-gamma) integral_8^9 f(v/2-1) dv and J^+ with F. From the linear sieve delay equations (s F(s))'=f(s-1), (s f(s))'=F(s-1), valid for the arguments s in [4,4.5], these integrals are exactly U_9-U_8 and V_9-V_8. This proves (S). The identical method works for any fixed macro shell between cutoffs u,v with 4<u<v; the appropriate DDE branch must hold. No cross-factor independence is used.

## 3. Sharpness of the existing positive information, even after adding (S)

This is a finite numerical-information model, NOT an arithmetic counterexample. Consider the symmetric matrix of nonnegative normalized pair masses on the disjoint types (P,A,B). All one-sided estimates from the same half-level input are

    c_X V_j <= [X,R_j] <= c_X U_j,   X=P,A,B, j=8,9.

Their sums also supply the bounds for source C_9, R_8, R_9 and any nonnegative linear combination of these. Add (S) for each source. At zero prime pairs, let

    M_PP=0,
    M_PA=V_8,
    M_PB=V_9-V_8,
    M_AB=47/25,
    M_AA=a U_9-V_8-47/25,
    M_BB=33/100.

By symmetry fill other entries. Then all masses are nonnegative and Z=M_AA+M_AB=a U_9-V_8=T. The P-row rough counts and P-shell upper bound are saturated exactly; A,R9 upper bound is saturated exactly. All remaining inequalities are strict, certified by the companion directed-rounding program:

    A,R8 = a U9-47/25 in (a V8,a U8),
    B,R8 = V9-V8+47/25 in (b V8,b U8),
    B,R9 = V9-V8+47/25+33/100 in (b V9,b U9),
    a(U9-U8)<47/25<a(V9-V8),
    b(U9-U8)<33/100<b(V9-V8).

The P-shell lower bound is satisfied since V9-V8>U9-U8. Therefore even using BOTH cutoffs for all these source types, symmetry, positivity, and the new sharper marked-shell bounds cannot improve the logical threshold T for forcing PP>0. Indeed every model with PP=0 satisfies Z=[A,R9]-[P,R8]<=T; our model attains equality. This does not claim sharpness among all possible analytic estimates, two-dimensional sieves, or all correlations of factor profiles. It shows exact sharpness of this specified finite set of one-dimensional inputs. It explains why the new true arithmetic shell estimate alone does not improve the old global lower bound for Z.

## 4. A stronger conceptual obstruction: even exact rough total densities need not detect prime pairs

For any finite collection of nested cutoffs u_1<...<u_k with c_{u_1}>=1, consider types P,A_1=C_{u_1},A_i=C_{u_i}\\C_{u_{i-1}} for i>=2, density vector d=(1,c_{u_1},c_{u_2}-c_{u_1},...). Buchstab's differential equation makes these differences nonnegative. Set v=(1,-1,0,...,0) and M=d d^T-v v^T. It is entrywise nonnegative: the only reduced entries are PP=0 and A_1,A_1=c_{u_1}^2-1>=0, while P,A_1 increases by 1. Every rough total R_{u_j} is the union of P and A_1,...,A_j; its indicator r_j satisfies v dot r_j=0. Consequently, for every source type i,

    (M r_j)_i=d_i (1+c_{u_j}),

and all rough-rough pairings have exactly their independent product main terms. Every shell A_j, j>=2, is also orthogonal to v and so even all pairings involving these shell types have independent main terms. Yet M_PP=0 and every composite-composite pair mass C_{u_i},C_{u_j} is c_{u_i}c_{u_j}-1. For u=8,9 this gives Z approximately 13.15223, while the independent benchmark is 14.15223 and the sufficient threshold is 13.36374. The program certifies that at 8,9 this exact-density model also fits every old and marked-shell inequality (because V_j<1+c_j<U_j and U9-U8<b<V9-V8).

This does not model the residue-class errors, the actual sequence, the signed truncated-Mobius weights, or the true Goldbach count. In particular it is not a claim that GRH or classical sieve estimates fail. It establishes that merely obtaining exact rough totals, no matter how many such nested cutoffs are introduced, is insufficient in this nonnegative count relaxation when c_{u_1}>=1. The missing information is a joint pair count within the common composite core, not precision on off-core shells alone. A possible analytic target is a positive improvement of the common-core covariance over the value -1. The arithmetic upper/lower estimates presently do not establish it.

## 5. Concrete interface for a different tool

An independent upper bound W for the full two-sided rough count [R8,R9] would yield another sufficient criterion, by the exact identity [P,P]=Z+[P,R8]+[P,R9]-[R8,R9]+o(1): namely Z>W-V8-V9 with a fixed margin. This improves the positive note's T only when W<a U9+V9 (about 22.779). Even an ideal product estimate for [R8,R9] would not by itself exclude the no-prime model in §4. The separate half-level linear-sieve product upper estimate U8 U9 is about 23.338, not sufficient to improve T; a higher-dimensional or genuinely joint sieve input is required for this approach. No numerical DHR bound is asserted: the asymmetric two-root / one-root cutoff profile would need its own certified constant.

## 6. Status

The actual new result is (S), proved by a marked linear sieve and the source-distribution argument. The exact finite obstruction proves that the current positive data, including (S), do not by themselves close the gap. The proof's analytic dependencies are the classical sieve/Buchstab/BV inputs in the reviewed positive note. No independent reproduction of all classical inputs is claimed. No new lower bound for Z beyond the old full lower bound, no claim of a universal parity impossibility, no use of unverified external Lean theorem. `check.py` gives rational directed interval bounds and 21 exact interval assertions (plus the monotone DDE integration). Finite arithmetic does not verify analytic sieve estimates. The pointwise sextic Goldbach problem remains OPEN.