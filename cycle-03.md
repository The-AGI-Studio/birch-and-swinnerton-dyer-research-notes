# Cycle 3 · A bounded numerical second derivative

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem and literature map](README.md) · [Cycle 2](cycle-02.md) · [Sources](sources.md) · [Replay script](compute_l_derivative.py)

## Computation

For 389.a1, the replay encloses the ordinary second derivative at the central point as follows. The displayed decimal estimate **1.51863300057 has absolute error at most 0.0000000226** under the stated interval-arithmetic model. Dividing the derivative enclosure by two gives the Taylor coefficient between 0.75931648899 and 0.75931651158.

```math
1.51863297799\leq L''(389.\mathrm{a}1,1)\leq1.51863302315.
```

We use 11a1, LMFDB label 11.a2, as a rank-zero control. Both curves have positive functional-equation sign because each has one split multiplicative prime and the real-place sign is minus one. The replay gives the central value approximately 0.25384186085591. The LMFDB L-function page displays 0.2538418608 at its shown precision. [Rank-zero L-function page](https://www.lmfdb.org/L/2/11/1.1/c1/0/0) The replay also encloses the control's second derivative between 0.02265610725 and 0.02265610964. Its nonzero central value exercises the completion correction that is numerically negligible for 389.a1. [389.a1 curve record](https://www.lmfdb.org/EllipticCurve/Q/389a1/) · [11a1 curve record](https://www.lmfdb.org/EllipticCurve/Q/11a1/)

## Method and error bound

Use the arithmetic normalization with centre 1. Let $`N`$ be the conductor, $`\lambda=2\pi/\sqrt{N}`$, and $`a_n`$ the coefficients of the weight-two newform attached to the curve. The coefficients through 128 were computed by point counting, the good-prime recurrence, the semistable bad-prime local factor and multiplicativity. In the Mellin integral the functional equation reflects the range below 1 into the range above 1. For these positive-sign curves, the two contributions add at the centre and the first derivative of the completed function vanishes there. [Dokchitser's Mellin-transform method](https://arxiv.org/abs/math/0207280)

```math
\Lambda(s)=\lambda^{-s}\Gamma(s)L(E,s),\qquad
\Lambda''(1)=2\int_1^\infty (\log t)^2\sum_{n\geq1}a_n e^{-\lambda nt}\,dt.
```

Differentiating the completed factor gives the following identity, where $`\gamma`$ is Euler's constant. The correction uses the computed central-value interval even for the rank-two target. We did not set it to zero by assumption.

```math
L''(E,1)=\lambda\Lambda''(1)
+\left((-\log\lambda-\gamma)^2-\frac{\pi^2}{6}\right)L(E,1),\qquad
L(E,1)=2\sum_{n\geq1}\frac{a_n}{n}e^{-\lambda n}.
```

The script splits the finite integration range into six panels through 128. Each uses composite Simpson quadrature with step sizes between 1/256 and 1/8. For a Simpson pair of half-width $`h`$, the absolute local error is bounded by $`h^5/90`$ times a bound on the fourth derivative. On the integration range the absolute bounds on the first five derivatives of $`g(t)=(\log t)^2`$, starting with order zero, are 25, 10, 12, 26 and 82. Consequently the term at rate $`k=\lambda n`$ has fourth-derivative bound $`|a_n|e^{-kt}(25k^4+40k^3+72k^2+104k+82)`$. We bound the sum of these exponentials over each panel's pair starts by a geometric series. [NIST DLMF §3.5(ii), equation 3.5.6](https://dlmf.nist.gov/3.5.E6)

The coefficient bound $`|a_n|\leq d(n)\sqrt{n}\leq2n`$ follows from the good-prime Hasse bound, the prime-power recurrence and the semistable bad-prime factors. At the left endpoint of each panel we keep the ceiling of 128 divided by that endpoint many coefficients. We bound the omitted Fourier terms on each panel and all terms above time 128 using $`(\log t)^2\leq t^2`$ and the exact integral of $`t^2e^{-kt}`$. Before undoing the completion, the target's Simpson error is below 7.09 × 10⁻⁸, the sum of the per-panel coefficient tails is below 4.10 × 10⁻¹⁶, and the time tail is below 4.23 × 10⁻¹³. The replay used mpmath 1.3.0 at 45 decimal digits of interval precision. The enclosure assumes its elementary interval operations behave as documented. [mpmath interval arithmetic](https://www.mpmath.org/doc/current/contexts.html)

Halving the step size in every panel gave a second enclosure from 1.51863299917 to 1.51863300199, contained inside the published interval.

## Failed control and limits

Run `python compute_l_derivative.py --omit-reflection` to omit the reflected half of the Mellin integral in the central-value check. This makes the control central value about 0.12692093043. The script rejects it with exit 1 because it misses the independent rank-zero reference band.

The computed real interval tests the magnitude and sign of the complex derivative. If the central zero has order two and the refined BSD formula holds, the arithmetic in Cycle 2 predicts that the period-and-regulator quotient is rational and an 11-adic unit. The interval supplies neither its exact rationality nor its 11-adic valuation. That comparison remains the next research question.
