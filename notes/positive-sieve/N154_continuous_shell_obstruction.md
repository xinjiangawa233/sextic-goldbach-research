# N154 — Continuous least-prime-factor shell obstruction

2026-12-14. PASS-MODEL in the separate adversarial AI paper review, limited to the specified least-factor count relaxation. Extends N153 §4, not an arithmetic counterexample. No Lean certification, human peer review, or Goldbach lower bound. See REVIEW.md.

## 1. Statement

Use N153's notation w(u)=u omega(u), c(u)=w(u)-1, U(u)=u exp(-gamma) F(u/2), V(u)=u exp(-gamma) f(u/2). F,f are the classical linear sieve functions, with F(s)=2 exp(gamma)/s for 0<s<=3 and f(s)=0 for 0<s<=2. For fixed 2<a<b, the raw marked-shell bounds, before use of delay equations, are

    J^-(a,b) = exp(-gamma) integral_a^b f(t/2-1) dt,
    J^+(a,b) = exp(-gamma) integral_a^b F(t/2-1) dt.

In a nonnegative pair-count relaxation, there is a single symmetric, locally finite measure M on the prime type P and the continuum of least-factor cutoff types (2,infinity), satisfying simultaneously:

* M(P,P)=0;
* for every source type or bounded nonnegative source test X, and every finite cutoff u>=2, d(X)V(u)<=M(X,R_u)<=d(X)U(u);
* for every 2<a<b, d(X)J^-(a,b)<=M(X,(a,b])<=d(X)J^+(a,b);
* for every u>=4, M(X,R_u)=d(X)w(u) exactly, and all shells above 4 have their independent product counts.

Here R_u={P} union (2,u], d is the density measure defined below; for a general source test d(X) means its integral and M(X,Y) its pairing. Tests have finite d-mass. This is only a count relaxation for the specified least-factor information, not the actual integers or an assertion about arbitrary weighted progression estimates. It strengthens N153 by incorporating *all* finite cutoffs, including those with c(u)<1, and the raw marked-shell bounds there. It does not include Chen switching constraints, full factor-profile tests, or signed truncated-Mobius identities.

## 2. Construction and proof

Let d=delta_P+dc(t) on the disjoint union of P and (2,infinity). Buchstab gives c(2)=0, c'(t)=omega(t-1)>0 for t>2. Also omega(t)<=1 by induction via (t omega(t))'=omega(t-1), starting with omega(t)=1/t on [1,2]. Thus 0<c'(t)<=1.

Put C=c(4). Since w(3)=1+log 2 and w'(t)=w(t-1)/(t-1),

    C >= log 2+log(3/2)=log 3>1,
    C <= log 2+(1+log 2)log(3/2)<2.

Define v=delta_P-C^{-1} 1_(2,4] dc and k=dv/dd, so k(P)=1, k(t)=-1/C for 2<t<=4, and k(t)=0 otherwise. Set M=d tensor d - v tensor v. The density 1-k(x)k(y) is nonnegative because |k|<=1. The measure is symmetric, M(P,P)=0, and

    M(X,R_u)=d(X)(1+c(u))-v(X)v(R_u).

For u>=4, v(R_u)=0, giving exact independent rough totals. For u in [2,4], writing z=c(u), the row density relative to d is

    1+z - k(x)(1-z/C).

It is nonnegative and at most max(1+1/C,1+C)<3, since the upper envelope is linear in z on [0,C]. For 2<=u<=4, V(u)=0 and U(u)=4. Thus all rough-row inequalities in this range hold.

For u>=4, the usual one-variable linear sieve on the integers, with level H^(1/2-delta), gives V(u)<=w(u)<=U(u) on passing H to infinity then delta to zero: the rough-integer count is (w(u)+o(1))H/log H by Buchstab, and the sieve density is exp(-gamma)/log(H^(1/u)). This uses no distribution conjecture. Hence all rough-row bounds hold.

For a shell t in (2,4], its conditional density relative to the source d is

    (1+k(x)/C)c'(t),

which lies in [0,1+1/C] subset [0,2). For such t the lower marked-shell integrand is zero, and the upper is 4/(t-2)>=2. Integrating proves the marked-shell inequalities on any compact interval within (2,4].

For t>4 the model has exact independent shell density c'(t). For completeness the one-variable marked sieve yields

    exp(-gamma) f(t/2-1) <= c'(t) <= exp(-gamma) F(t/2-1).

Proof: count integers m<=H with smallest prime factor p in (H^(1/b),H^(1/a)] and m composite, for any 4<=a<b finite. Mark p and sieve the quotient m/p at p with level D/p, D=H^(1/2-delta). The integer progression errors per modulus are O(1); even if summed over all pairs (p,d) they are O(D log log H), hence negligible compared with H/log H. Repeated p and m=p cost a power saving. The linear sieve main terms, after Mertens and H then delta limits, are J^-(a,b) and J^+(a,b) in H/log H units. Buchstab's true shell count is c(b)-c(a) in those units. Divide by b-a and let b approach a using continuity. Thus every shell above 4 meets the claimed constraints; split shells crossing 4 into two pieces. Integration over nonnegative source tests completes the proof.

## 3. Consequence and exact scope

For any u,v>=4, the composite pair mass is

    M(C_u,C_v)=c(u)c(v)-1,

but every rough total including the prime slot is exact. In particular no number of additional least-factor cutoff refinements, even below 4, can eliminate this model using only the half-level one-dimensional rough and marked-shell bounds. This does not rule out new arithmetic input or more detailed profiles. A necessary direction for improving the positive route is an independent constraint not implied by this relaxation, e.g. genuinely joint factor-profile information or a signed weight that detects the prime/core mode v.

This note uses the standard Buchstab and linear sieve theorems already used in N153; it proves the measure construction and small-cutoff extension directly. The actual source BV argument in sextic_positive.md was reviewed separately; it is not re-proved in this model note. The latest retrieved preprint Directed Buchstab Quadrature (Hexagon 2612.00670v1, 2026-12-07) concerns a factor-restricted Goldbach sieve; no theorem from it is invoked.