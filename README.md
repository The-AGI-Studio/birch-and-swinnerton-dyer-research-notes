# Birch and Swinnerton-Dyer conjecture research notes

The Birch and Swinnerton-Dyer conjecture asks whether the number of independent rational points on an elliptic curve equals the order of vanishing of its L-function at the central point.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

These notes use cited theorems and reproducible derivative bounds to explain the documented double zeros of the L-functions for elliptic curves 389.a1 and 433.a1.

## Status on 30 November 2026

The general conjecture remains open. The Clay Mathematics Institute lists it as unsolved. OpenAI's 7 October preprint claims the full formula when the Selmer corank is at most one at some prime, a condition that excludes every curve of algebraic rank at least two. In their 8 November preprint, Ashay Burungale and Ye Tian prove that finiteness of the full 2-power Selmer group implies a nonzero central L-value for a rational elliptic curve with an abelian two-division field. They credit OpenAI’s quadratic-twist deformation approach and prove this narrower rank-zero converse. Xin Wan, Zerui Xiang and Ruichen Xu’s 22 November preprint claims the full Birch–Swinnerton-Dyer leading-term formula for elliptic curves over the rationals with complex multiplication and analytic rank one. We found no refereed acceptance or independent proof-assistant verification of a general solution. [Clay Mathematics Institute](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/) · [OpenAI manuscript](https://aixiv.online/abs/2610.00532) · [Burungale and Tian](https://arxiv.org/abs/2611.11566v1) · [Wan, Xiang and Xu](https://arxiv.org/abs/2611.29641v1)

Yoshinori Shimizu posted a general BSD claim to Zenodo. The linked version 1.0 is dated 31 August 2025, labels itself a working draft and points to a newer version. This search found neither a named independent verification nor a proof-assistant check of that claim. We did not referee it. The OSVerify report concerns the narrower October OpenAI manuscript. Its public report lists one minor finding and is evidence of review activity, with no independent human or machine certification established there. [Shimizu's deposited draft](https://zenodo.org/records/17010555) · [OSVerify report and finding](https://osverify.github.io/cases/exact-bsd-low-selmer-corank.html)

## The Clay statement and the refined formula

Wiles's official description takes an elliptic curve $`C`$ over $`\mathbb{Q}`$ with a model $`y^2=x^3+ax+b`$ over the integers. It uses the incomplete Euler product $`L(C,s)`$ with the factors at primes dividing $`2\Delta`$ omitted, where $`\Delta`$ is the discriminant of the cubic. The conjecture states that its Taylor expansion at $`s=1`$ has the following form, with the exponent equal to the rank of the group of rational points. [Wiles, official problem description, page 2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2)

```math
L(C,s)=c(s-1)^r+\text{higher order terms},\qquad c\ne 0,\qquad r=\mathrm{rank} C(\mathbb{Q}).
```

In particular, $`L(C,1)=0`$ if and only if $`C(\mathbb{Q})`$ is infinite. Wiles states the leading-term formula as a refinement. In modern notation, restore all local Euler factors to obtain the Hasse–Weil L-function $`L(E,s)`$. With $`r`$ as above, the refined conjecture predicts finiteness of the Tate–Shafarevich group $`\mathrm{Sha}(E/\mathbb{Q})`$ and the identity below. Here $`\Omega_E`$ is the integral of the absolute minimal Néron differential over all of $`E(\mathbb{R})`$, $`\mathrm{Reg}(E/\mathbb{Q})`$ is the Néron–Tate regulator of a basis modulo torsion (one at rank zero), $`c_p`$ are the finite-prime Tamagawa numbers, and the denominator is the square of the torsion order. [Wiles, remark 1](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) · [Jetchev, Skinner and Wan, equation (1.1)](https://arxiv.org/pdf/1512.06894)

```math
\frac{L^{(r)}(E,1)}{r!}
=\frac{\Omega_E\,\mathrm{Reg}(E/\mathbb{Q})\,\#\mathrm{Sha}(E/\mathbb{Q})\,\prod_p c_p}{(\#E(\mathbb{Q})_{\mathrm{tors}})^2}.
```

## Established results and recent work

| Area | Result and scope | Sources |
| --- | --- | --- |
| Analytic rank zero and one | Gross–Zagier and Kolyvagin, together with modularity over the rationals, give algebraic rank equal to analytic rank and finite Tate–Shafarevich group in both cases. Rank zero means a nonzero central value. Rank one means a simple central zero. The theorem gives rank and finiteness. Determining the order of the finite group requires further results. | [Wiles, historical account](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=3) · [Burungale, Skinner, Tian and Wan, introduction](https://arxiv.org/abs/2409.01350v2) |
| Rank-zero leading term | Burungale and Flach's theorem applies to rational curves with complex multiplication and a nonzero central value. Their more general statement over number fields assumes an abelian torsion field over the CM field. | [Burungale and Flach](https://arxiv.org/abs/2206.09874) · [Wan, Xiang and Xu, introduction](https://arxiv.org/abs/2611.29641v1) |
| Rank-one leading term | Jetchev, Skinner and Wan obtain a prime-by-prime formula, including good primes at least five with irreducible residual representation for semistable curves of analytic rank one. Wan, Xiang and Xu's November preprint states the full formula for rational CM curves of analytic rank one. We record the latter as a preprint result. | [Jetchev, Skinner and Wan](https://arxiv.org/abs/1512.06894) · [Wan, Xiang and Xu](https://arxiv.org/abs/2611.29641v1) |
| Average rank and proportions | In the height ordering of all rational elliptic curves, Bhargava and Shankar obtain average 2-Selmer size three and average 5-Selmer size six. Their 5-Selmer paper gives an upper bound below 0.885 on average rank. Bhargava, Skinner and Zhang prove that more than 66.48 percent of rational elliptic curves, in the height-ordered lower-limit proportion, have equal analytic and algebraic ranks and finite Tate–Shafarevich group. The result gives a population bound and leaves the full leading-term formula open in general. | [2-Selmer paper](https://arxiv.org/abs/1006.1002) · [5-Selmer and average rank](https://arxiv.org/abs/1312.7859) · [Majority theorem](https://arxiv.org/abs/1407.1826) |
| Cyclotomic Iwasawa theory, ordinary primes | The main conjecture identifies the characteristic ideal of the relevant dual Selmer module with the ideal generated by a p-adic L-function, under the specified formulation and hypotheses. Kato's Euler system gives one divisibility and Skinner–Urban give the reverse in a large ordinary class. In suitable analytic-rank-zero cases, specialization yields the corresponding prime part of BSD. Burungale, Castella and Skinner remove earlier residual ramification hypotheses. Their cyclotomic and anticyclotomic equalities after inverting p assume good ordinary reduction at p > 3 and residual irreducibility. The anticyclotomic theorem also assumes an imaginary quadratic field of odd discriminant other than −3 in which the conductor primes and p split. The integral cyclotomic equality additionally requires their Tate-module image condition, and the integral anticyclotomic equality requires residual surjectivity. Xu’s September preprint treats Kato’s main conjecture for ordinary cuspidal newforms of even weight at least two, under its stated level, nebentype, image and residual irreducibility hypotheses. | [Kato](https://www.numdam.org/item/AST_2004__295__117_0/) · [Skinner and Urban, theorems 1–2](https://www.math.columbia.edu/~urban/eurp/MC.pdf) · [Burungale, Castella and Skinner](https://web.math.ucsb.edu/~castella/BCS-print.pdf#page=2) · [Xu](https://arxiv.org/abs/2609.38558v1) |
| Anticyclotomic and supersingular results | In rank one, an anticyclotomic main conjecture and a p-adic Gross–Zagier formula help compare a Heegner point with the relevant Selmer group. Burungale, Skinner, Tian and Wan establish supersingular cases of Kobayashi's main conjecture and corresponding prime parts of the BSD formula in analytic ranks zero and one, under their stated hypotheses. They also give infinite families of non-CM twists satisfying full BSD. The higher-rank problem still needs a comparison between the relevant p-adic leading terms and the complex Taylor coefficient. | [Jetchev, Skinner and Wan](https://arxiv.org/abs/1512.06894) · [Burungale, Skinner, Tian and Wan, theorems 1.3–1.7](https://arxiv.org/abs/2409.01350v2) |
| The recent Lean-checked Riemann work | Alpöge's release and the independently replayed shorter Lean edition address the Riemann zeta function and Dirichlet L-functions. Dirichlet characters give degree-one L-functions. An elliptic curve over the rationals has the degree-two L-function of a weight-two modular form. Even an elliptic-curve analogue of GRH would locate nontrivial zeros on the central line while leaving the multiplicity at its centre to be determined. The Lean work supplies a model for checking statements and dependencies. It supplies no rank equality, Tate–Shafarevich finiteness or leading coefficient for an elliptic curve. | [Alpöge's announcement](https://alpo.ge/remark.pdf) · [Sutherland's verification of the shorter release](https://math.mit.edu/~drew/shortgrh/) · [Wiles, modularity and the central order](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) |

## First research cycle

[Three ranked research directions and the first exact computation](cycle-01.md) records the finite-field obstruction that rules out applying the October low-corank claim to 389.a1, together with the independent-point calculation and its failed controls. The [replay script](check_389a1.py) requires only Python 3.8 or newer.

[Cycle 4](cycle-04.md) computes the second cyclotomic coefficient at 11 and compares it with the published regulator. [Cycle 5](cycle-05.md) recomputes that regulator from the curve and its rational points. [Cycle 6](cycle-06.md) machine-checks the finite calculation at 11 with Lean.

[Cycle 7](cycle-07.md) combines the real period, regulator and second derivative to enclose the classical quotient. [Cycle 8](cycle-08.md) checks the exact polynomial certificate used in the regulator bound.

[Cycle 9](cycle-09.md) audits the analytic rank of 389.a1 using published theorems and the bounded second derivative. [Cycle 10](cycle-10.md) machine-checks the final step about the first nonzero coefficient.

[Cycle 11](cycle-11.md) encloses the positive second derivative using only rational arithmetic. [Cycle 12](cycle-12.md) checks two exact tail-budget comparisons in Lean.

[Cycle 13](cycle-13.md) replays one complete integration cell in Lean. [Cycle 14](cycle-14.md) checks the outward-rounding rule.

[Cycle 15](cycle-15.md) checks all 48 steps of the signed polynomial calculation in one integration cell and bounds the extra widening from rounding. [Cycle 16](cycle-16.md) checks the four-corner enclosure and one signed Horner step in Lean.

[Cycle 17](cycle-17.md) carries the signed polynomial enclosure through all 48 steps for rational inputs in one cell. [Cycle 18](cycle-18.md) compares two exact evaluations at a rational point between grid marks.

[Cycle 19](cycle-19.md) replays the rational arithmetic for the exponential input band of one cell. [Cycle 20](cycle-20.md) checks the constants, Taylor arithmetic and endpoint updates in Lean.

[Cycle 21](cycle-21.md) checks the logarithm endpoints and reconstructs the contribution of one cell. [Cycle 22](cycle-22.md) checks the combined contribution in Lean and catches a rounding error hidden by the final interval.

For claims made in this repository, we use the label **proved** only after a proof assistant accepts the stated theorem, a non-authoring reviewer tries unsuccessfully to break it, and the research lead approves the claim. Computations and failed attempts carry their own labels. Established results in the literature are attributed to their sources.

The notes and replay code are available under the [MIT License](LICENSE). Cited works retain their own terms.
