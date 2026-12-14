# Sextic Goldbach Research

**Initial public research snapshot — 2026-12-13.**

AI-assisted mathematical research on Goldbach representations at sextic targets $H=2n^6$, primarily under Dirichlet GRH. The eventual pointwise assertion that every sufficiently large sextic target is the sum of two primes remains **OPEN**. This repository records intermediate mathematical arguments, their assumptions, and reproducibility materials; it does not announce a proof of that assertion or of GRH.

## Research notes

| Note | Scope | Review status |
|---|---|---|
| [Discrete mean-square theorem](notes/sextic_discrete.md) | Polylogarithmic windows of sextic targets; Goldbach weighted counts and a fixed Möbius-divisor profile | Conditional paper audit: [report](reviews/discrete/independent_review.md) |
| [Multiplicative transfer](notes/multiplicative_transfer.md) | Stability under sparse prime sign changes; divisor-defect criterion and critical-scale examples | Preliminary paper check; full external review outstanding |
| [Reflected-prime return](notes/sextic_return.md) | Uniform weighted return estimates and exclusion of a specified multiplicative proxy | Conditional paper audit: [report](reviews/return/independent_review.md) |
| [Multiplicative rigidity](notes/sextic_rigidity.md) | A mean-square constraint on prime sign changes under the stated reciprocal-mass hypothesis | Conditional paper audit: [report](reviews/rigidity/independent_review.md) |

The first note uses $X=2N^6$, $L=\log X$, fixed $A\ge1$, $P=L^{64(A+8)}$, $J=\lceil P^8\rceil$ and $t_j=2(N+j)^6$. Its candidate theorem is
$$
\frac1J\sum_{j=1}^{J}\left(\left|\frac{G(t_j)}{t_j}-S(t_j)\right|^2+|C_{t_j}(\mu)|^2\right)\ll_{A,f} L^{-A}
$$
under Dirichlet GRH. This is an asymptotic statement with very large fixed logarithmic exponents, not a practical finite-range result or a bound on every target. The other notes retain their stated hypotheses and limited conclusions.

See [definitions and dependency ledger](DEPENDENCIES.md) for the fixed profile and the inherited small-factor localization input. The source notes are preserved in Chinese; the AI-generated adversarial audit reports are in English. References to other research files in the original notes are historical; the entire internal working archive is not part of this snapshot.

## Reproducibility

Each note has a corresponding original finite verification program and replay log under [checks/](checks/). The discrete and return audits also include their independently authored finite checks under [reviews/](reviews/). Run the Python 3 scripts with assertions enabled. The finite tests check identities and parameter bookkeeping, not asymptotic prime-distribution estimates.

The initial source and review snapshots have a [SHA-256 manifest](SHA256SUMS). From the repository root, run: 

    sha256sum -c SHA256SUMS

## Status and attribution

The manuscripts and internal reviews were produced in an AI-assisted research workflow. The term "independent review" in the archived reports means a separate adversarial AI review of the submitted material, not independent human or journal refereeing. None of these notes has been formally certified in Lean by this repository. All use of Dirichlet GRH and other inherited results is conditional as stated in the respective notes; no announced proof of GRH is accepted as established here.

The proofs, if correct, concern intermediate results only. They do not exclude all isolated anomalies or all multiplicative proxy models. Novelty and precedence relative to the full literature have not been established. The public commit records the availability of this particular research snapshot, not a claim of first discovery. Relevant earlier work is cited in the original notes.

Unreviewed follow-up drafts and unfinished pointwise attack materials are not included in this initial snapshot. No license is assigned by this release.

## 2026-12-14 update

[Positive sieve bounds and least-factor obstructions](notes/positive-sieve/README.md): three reviewed research notes, a scoped adversarial AI review record and two directed-rounding Python certificates. These results establish intermediate sieve bounds and countermodels to specified information relaxations, not a counterexample to Goldbach. Later N156–N158 drafts remain under review.
