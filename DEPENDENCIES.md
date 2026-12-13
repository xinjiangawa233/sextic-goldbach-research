# Definitions and dependency ledger

This note makes the inherited interfaces explicit without publishing the entire working archive. The following definitions are taken from the N115/N116 inputs to the four manuscripts.

Let $H=2n^6$, $L=\log H$ and
$$
S(H)=2C_2\prod_{\substack{p\mid H\\p>2}}\frac{p-1}{p-2},\qquad
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
$$
Here $\mu$ is the Möbius function, $\Lambda$ is the von Mangoldt function (including prime powers), and
$$
G(H)=\sum_{1<m<H}\Lambda(m)\Lambda(H-m),\qquad
D_Hf(m)=\sum_{d\mid m}\mu(d) f(\log d/L),
$$
$$
C_H(s)=\frac{L}{HS(H)}\sum_{1<m<H}\Lambda(H-m)s(m)D_Hf(m).
$$
The Möbius function inside $D_Hf$ is never changed when the exterior weight $s$ changes.

## Fixed N27 profile

Write $(z)_+=\max(z,0)$. Define for $0\le x\le 1/2$
$$
h(x)=x-1050\left[(x-0.0001)_+^2-(x-0.0006)_+^2\right]
+\frac{500}{81}\left[(x-0.005325)_+^2-(x-0.009375)_+^2\right].
$$
Define $g(1/2-x)=h(x)$ and extend antisymmetrically by $g(1-t)=-g(t)$ to $[0,1]$. The profile used in the notes is
$$
f(t)=(1/2-t-g(t))\mathbf1_{t<1/2}
$$
on $[0,1]$, extended by zero on the right. In particular $f(0)=1/2$, $f'(0)=-1$, $f$ vanishes for $t\ge0.4999$, and it is fixed $C^1$ piecewise quadratic. The support of $g$ is contained in $[157/320,163/320]$. The rigidity argument uses this specific profile, not just arbitrary Lipschitz regularity. The original notes explain the additional derivative properties used there.

## Inherited N20 input

For results that explicitly invoke N20, the required input is the following fixed-profile small-factor absolute tail (here $P^-(m)$ is the least prime factor of $m>1$):
$$
\limsup_{n\to\infty}
\frac{L}{HS(H)}\sum_{\substack{1<m<H\\P^-(m)\le H^\rho}}\Lambda(H-m)|D_Hf(m)|
\ll_f \rho^{2-4/\pi},\qquad 0<\rho<1/2.
$$
The limit is taken at fixed $\rho$, and then $\rho$ decreases to zero. N20 was internally paper-reviewed; its full proof is not included in this first public snapshot. Readers should treat the displayed bound as an explicit inherited input when assessing those conclusions, not as an independently reproduced theorem in this repository.

## Dependency boundaries

- Discrete mean-square (T): Dirichlet GRH, classical Dirichlet L-function tools, and the fixed regularity and support of the profile. Does not require N20 or the numerical P1 certificate.
- Multiplicative transfer: N20 for the stability estimates. The specific sharpness construction uses (T) in addition, hence Dirichlet GRH. The elementary upper-bound sieve is included in the manuscript.
- Return: Dirichlet GRH and the local energy/weighted mean-square estimates within the discrete manuscript. The true-anomaly implication (11) additionally inherits N20. The proxy-specific argument also uses the sparse construction and its stated bounds.
- Rigidity: Dirichlet GRH, the earlier discrete and return estimates, the reciprocal-mass hypothesis (H), and the fixed N27 profile. Its final scalar-comparison consequence uses N20. It is not a proof of the original pointwise problem.

The archived manuscripts contain relevant source citations and review instructions. Other internal research notes, numerical certificates, and unfinished routes are intentionally omitted. No general claim about the original Cap-four P1 problem is made here. Relevant context includes Aquila, [2612.00985v1](https://hexagonmath.org/2612.00985v1), and the corrected Henriot sieve result, [doi:10.1017/S0305004114000280](https://doi.org/10.1017/S0305004114000280); this ledger does not independently certify those sources.
