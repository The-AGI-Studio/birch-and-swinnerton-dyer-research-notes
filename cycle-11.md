# Cycle 11 · A rational certificate for the positive second derivative

We tested whether the second derivative for 389.a1 stays above zero when the calculation uses only integers and fractions. The entire resulting interval was positive, and the same calculation on a rank-zero curve matched its reference values. This strengthens the analytic-rank calculation for one curve and leaves the exact leading-term formula and the general conjecture open.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem and literature map](README.md) · [Cycle 9 rank audit](cycle-09.md) · [Rational replay script](certify_derivative_389.py)

## Result and analytic input

The computation gives the following enclosure for the second derivative at the centre in the arithmetic normalization. This wider rational interval contains the interval from the earlier floating-interval computation.

```math
1.504711705263\leq L''(389.\mathrm{a}1,1)\leq 1.532493386416.
```

Write $`\lambda=2\pi/\sqrt{N}`$ and $`a_n`$ for the curve's Fourier coefficients. The positive functional-equation sign gives the following expression for the second derivative of the completed function.

```math
J=\int_1^\infty (\log t)^2\sum_{n\geq 1} a_n e^{-\lambda n t}\,dt,
\qquad \Lambda''(1)=2J.
```

Cycle 9 supplies exact vanishing of the central value and first derivative for 389.a1. With these inputs the ordinary second derivative is $`2\lambda J`$. For the rank-zero control 11a1 (LMFDB 11.a2), the centre has nonzero value, so we check the completed second derivative and the central value separately. Both curves have one split multiplicative prime and positive functional-equation sign. [Cycle 9, identities and local signs](cycle-09.md) · [Dokchitser's Mellin method](https://arxiv.org/abs/math/0207280) · [389.a1 model and modular data](https://www.lmfdb.org/EllipticCurve/Q/389a1/) · [11a1 model and rank](https://www.lmfdb.org/EllipticCurve/Q/11a1/)

## Finite calculation and rounding

Keep the first 48 coefficients and partition the time interval from 1 to 48 into 3,008 cells of width 1/64. The script counts solutions modulo good primes and the split-multiplicative reduction where it occurs among these primes. With the singular point included at a bad prime, the same counting expression gives $`a_p=1`$ for a split node. The local recurrences and multiplicativity give all 48 coefficients. The script compares the first eleven target coefficients to the curve record. [Cycle 3, coefficient rules](cycle-03.md) · [LMFDB 389.a1 q-expansion](https://www.lmfdb.org/EllipticCurve/Q/389a1/)

- **Rate.** Machin's identity is $`\pi=16\arctan(1/5)-4\arctan(1/239)`$. It follows by evaluating the tangent of $`4\arctan(1/5)-\arctan(1/239)`$ and checking that the angle lies between 0 and $`\pi/2`$. Sixteen alternating arctangent terms give a lower bound, with the next term $`x^{33}/33`$ bounding the remainder at each argument $`x`$. An integer square root of $`10^{24}N`$ brackets $`\sqrt{N}`$ between adjacent multiples of $`10^{-12}`$. The rate endpoints use exact rational division.
- **Exponential.** For $`x\geq 0`$, the Taylor polynomials of degrees 21 and 20 respectively lower- and upper-bound $`e^{-x}`$. The signs follow from Taylor's remainder, and the gap is $`x^{21}/21!`$. Use these at $`x=\lambda`$ and $`x=\lambda/64`$ to enclose the starting value and the per-cell multiplier. Multiplying those intervals recursively encloses $`q(t)=e^{-\lambda t}`$ at every node.
- **Logarithm.** Write $`t=2^k u`$ with $`1\leq u\leq 2`$, and put $`z=(u-1)/(u+1)`$. For the ten terms of $`\log u=2\sum_{j\geq0}z^{2j+1}/(2j+1)`$, the lower approximation's missing tail is at most $`2z^{21}/(21(1-z^2))`$. The same formula at $`u=2`$ brackets $`\log 2`$. Add $`k\log 2`$ with interval endpoints.
- **Cells.** Each cell uses the left and right grid endpoints to bracket its decreasing $`q(t)`$ and increasing $`\log t`$. Interval Horner evaluation bounds the signed coefficient polynomial on the entire cell. The pointwise product enclosure times the cell width bounds its integral, so no separate quadrature remainder enters. Each fixed-point conversion and multiplication rounds outward on a grid of step $`10^{-12}`$, by less than one step per endpoint. All other additions, divisions used to derive bounds, and the final multiplication by the rate use exact integers or fractions.

## The two omitted tails

At good primes, the local roots have magnitude $`\sqrt p`$, giving $`|a_{p^e}|\leq(e+1)p^{e/2}`$. The split-multiplicative factors obey that bound as well. Multiplicativity and the divisor-pair bound give $`|a_n|\leq d(n)\sqrt n\leq 2n`$. On the integration range $`(\log t)^2\leq t^2`$. Integrating $`t^2e^{-kt}`$ from a cutoff to infinity and summing a geometric series gives the following bounds. Here $`M=48`$ is the coefficient cutoff, $`T=48`$ is the time cutoff, $`\ell`$ is a positive lower bound for $`\lambda`$, $`q`$ is an upper bound for $`e^{-\lambda}`$, and $`K=\ell(M+1)`$.

```math
B_{\rm Fourier}
=\frac{2}{\ell}\left(1+\frac{2}{K}+\frac{2}{K^2}\right)
\frac{q^{M+1}}{1-q},
\qquad
B_{\rm time}
=\frac{2}{\ell}\left(T^2+\frac{2T}{\ell}+\frac{2}{\ell^2}\right)
\frac{q^T}{1-q^T}.
```

The first bound controls the omitted coefficients on the finite range, conservatively integrated from 1 to infinity. The second controls the full series beyond time 48. Both formulas decrease as the rate lower bound increases and increase as the exponential upper bound increases. With $`\ell=3/10`$ and $`q=3/4`$ they are strictly below $`1/40000`$ and $`1/50`$ respectively. The replay verifies those uniform bounds and uses the tighter rational inputs for each curve.

| Quantity | 389.a1 | Rank-zero control 11a1 |
| --- | --- | --- |
| Finite integral | [2.365436133355, 2.401496954696] | [0.016597195451, 0.017609688796] |
| Absolute Fourier tail bound | 0.000004346675 | 0.000000000001 |
| Absolute time tail bound | 0.003767098496 | 0.000000000001 |
| Infinite integral $`J`$ | [2.361664688185, 2.405268399865] | [0.016597195451, 0.017609688797] |

The rank-zero control gives a central value in [0.253841860855, 0.253841860858], containing the database's reported value at the shown precision. Here the central-value sum is $`2\sum_{n\geq1}a_nq^n/n`$, with omitted tail at most $`4q^{49}/(1-q)`$ using the upper enclosure for $`q`$. The completed second derivative lies in [0.033194390903, 0.035219377593]. This contains the independently evaluated control band [0.03419187944, 0.03419188070] from Cycle 3 after undoing that cycle's completion correction. [LMFDB 11a1 special value](https://www.lmfdb.org/EllipticCurve/Q/11a1/) · [Cycle 3 control](cycle-03.md)

## Replay and failed certificate

Run `python certify_derivative_389.py` with Python's standard library. The replay checks the uniform tail budgets, the control values and the coarser stated lower and upper endpoints 7/5 and 8/5 for the target derivative. Run `python certify_derivative_389.py --broken-bound` to submit 2 as the claimed lower endpoint with all other inputs unchanged. The computed upper endpoint is below 2 and the checker exits 1.

This is a reproducible rational-arithmetic enclosure. Its elliptic-curve and analytic inputs are the local factors, the functional equation, the integral representation, the coefficient bounds and the exact lower vanishing audited in Cycle 9. It leaves the exact value of the leading-term quotient open. [Cycle 7, quotient comparison](cycle-07.md)
