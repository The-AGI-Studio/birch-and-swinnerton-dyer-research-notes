# Cycle 7 · A numerical enclosure of the classical BSD quotient

We calculated the real period and regulator of 389.a1 and combined them with the second derivative of its L-function. The resulting interval contains 1 and excludes every other integer. This is a numerical check of the expected value for this curve and leaves the exact value and the general conjecture open.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem statement](README.md) · [Derivative calculation](cycle-03.md) · [11-adic comparison](cycle-05.md) · [Replay](enclose_classical_quotient.py)

## Enclosures for 389.a1

The quotient here is $`L''(E,1)/(2\Omega_E R)`$, where $`\Omega_E`$ is the total real Néron period and $`R`$ is the real regulator. The script computes the period and the regulator from the equation and the basis recorded by LMFDB, without using the database's period or regulator values as inputs. It replays the [Cycle 3 derivative routine](compute_l_derivative.py) for the numerator. The table shows outward rounding of those calculations under the mpmath interval model.

| Quantity | Lower bound | Upper bound |
| --- | ---: | ---: |
| Total real Néron period | 4.98042512171011015 | 4.98042512171011016 |
| Real regulator | 0.15245219228 | 0.15246314619 |
| Complex second derivative at the centre | 1.51863297799 | 1.51863302315 |
| Classical quotient | 0.99998051651 | 1.00005239627 |

The quotient interval is narrower than 0.0000719. The torsion order and finite Tamagawa product are both one for this curve. If the rank and refined BSD identities hold, the quotient is the order of the Tate–Shafarevich group, and 1 is the only integer permitted by this enclosure. The interval supplies no independent rationality, integrality or 11-adic valuation statement. [Curve model, basis and local data](https://www.lmfdb.org/EllipticCurve/Q/389a1/) · [Classical leading-term normalization](https://arxiv.org/pdf/1512.06894)

## Bounding the period

Complete the square in the given equation, so that $`Y=2y+1`$ and $`Y^2=4f(x)`$ for a monic cubic $`f`$. The differential is $`dx/Y`$. Exact rational bisection isolates the roots. For three real roots $`r_1<r_2<r_3`$, the elliptic-integral substitution gives the period over both real components below. The geometric and arithmetic iterates enclose the limiting arithmetic–geometric mean from below and above. The replay propagates the root intervals through eight such steps. [NIST DLMF §19.8(i)](https://dlmf.nist.gov/19.8.i)

```math
\Omega_E=\frac{2\pi}{\mathrm{AGM}(\sqrt{r_3-r_1},\sqrt{r_3-r_2})}.
```

For the one-real-root control, write $`f(r+u)=u(u^2+bu+c)`$. The substitutions $`u=\sqrt c\,t^2`$ and $`t=\tan\theta`$ give the one-component period. [NIST DLMF §19.8(i)](https://dlmf.nist.gov/19.8.i)

```math
\Omega_E=\frac{\pi}{\mathrm{AGM}(c^{1/4},\sqrt{(2\sqrt c+b)/4})}.
```

## Bounding the regulator

Use the BSD height convention $`\widehat h(P)=\lim_n4^{-n}h_x(2^nP)`$, with $`h_x=\log\max(|X|,|Z|)`$ for the reduced pair $`x=X/Z`$. The pairing is the polarization with a factor of one half. The computation uses the basis $`P=(0,0),Q=(1,0)`$ and the sum from Cycle 1. [Müller and Stoll, §2](https://www.mathe2.uni-bayreuth.de/stoll/papers/ellheights-arXiv-v2.pdf) · [Magma height and pairing convention](https://magma.maths.usyd.edu.au/magma/handbook/text/1567) · [LMFDB basis](https://www.lmfdb.org/EllipticCurve/Q/389a1/)

For the target curve, the affine numerator and denominator of the x-coordinate duplication map are $`F=x^4+4x^2-2x+3`$ and $`G=4x^3+4x^2-8x+1`$. Homogenize both to degree four to form $`F_h,G_h`$. With $`M=\max(|X|,|Z|)`$, their absolute values are at most $`17M^4`$ by the triangle inequality. The numerator is at least $`M^4`$ because

```math
F_h-X^4-Z^4=3X^2Z^2+(XZ-Z^2)^2+Z^4.
```

The replay also checks the exact polynomial identity

```math
(144-32x-48x^2)F+(-43+40x-4x^2+12x^3)G=389.
```

A common divisor of the homogeneous outputs is coprime to $`Z`$, since the numerator is $`X^4`$ modulo $`Z`$ and the input pair is primitive. Dehomogenizing modulo the common divisor therefore shows that it divides 389. One doubling changes the naive height, after subtracting four times the input height, by an amount between $`-\log 389`$ and $`\log 17`$. Summing the geometric tail gives the following interval after $`n`$ exact projective doublings.

```math
\widehat h(P)\ \in\
4^{-n}\left(h_x(2^nP)+[-\log 389,\log 17]/3\right).
```

The replay applies this bound to $`P,Q,P+Q`$ and evaluates the two-by-two pairing determinant with interval arithmetic. Nine doublings produce the displayed result. Eight doublings give the wider quotient interval [0.99993125316, 1.00021871671], which contains the nine-doubling interval.

## Control and replay

Run `python enclose_classical_quotient.py` with Python and mpmath 1.3.0. For the rank-zero control 11a1, the regulator is one by the empty determinant convention. The same replay gives a total real period of about 1.26920930428 and a quotient around 0.2, consistent with its tabulated period and central value. `--halve-control-period` deliberately halves the control period, returns a quotient around 0.4, and exits 1 because it misses the reference band around 0.2. [11a1 period and rank](https://www.lmfdb.org/EllipticCurve/Q/11a1/) · [11a1 L-function](https://www.lmfdb.org/L/2/11/1.1/c1/0/0)
