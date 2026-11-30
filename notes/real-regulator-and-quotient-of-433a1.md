# The real regulator and classical quotient of 433.a1

We calculated how two rational points on 433.a1 pair under the real height, then combined the result with the earlier period and derivative bounds. The quotient lies between 0.990090312459 and 1.009865287279, so 1 is the only integer in that interval. This is a numerical enclosure for one curve, and an exact value would require a separate argument.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

## 1. The height and the duplication map

**1. Convention.** On the minimal equation $`E:y^2+xy=x^3+1`$, take the published Mordell–Weil basis $`P=(0,1),Q=(-1,1)`$. The horizontal line through them meets the curve at $`(1,1)`$. Negation takes $`(x,y)`$ to $`(x,-x-y)`$, so $`P+Q=(1,-2)`$. Use the regulator of the free Mordell–Weil group in the classical BSD normalization:
```math
h(U)=\lim_{n\to\infty}4^{-n}\log\max(|X_n|,|Z_n|),\quad
x(2^nU)=X_n/Z_n,\quad
R=h(P)h(Q)-\left(\frac{h(P+Q)-h(P)-h(Q)}2\right)^2 .
```
Here $`(X_n,Z_n)`$ is a primitive integral pair. The height is the one for twice the divisor at infinity, so the pairing has the displayed factor of one half. The published basis is an input. The tabulated period, heights and regulator are not used to fit the height calculation. [LMFDB, generators and normalization cross-check](https://www.lmfdb.org/EllipticCurve/Q/433/a/1) · [Müller–Stoll, §2, canonical height and the duplication map](https://www.mathe2.uni-bayreuth.de/stoll/papers/ellheights-arXiv-v2.pdf#page=3) · [Magma, height and regulator conventions](https://magma.maths.usyd.edu.au/magma/handbook/text/1567)

**2. Exact input to the bound.** The Weierstrass invariants used by the duplication formulas are $`b_2=1,b_4=0,b_6=4,b_8=1`$. The affine numerator and denominator are $`F(x)=x^4-8x-1`$ and $`G(x)=4x^3+x^2+4`$. For example the double of $`P`$ has x-coordinate $`F(0)/G(0)=-1/4`$, which also follows from the tangent of slope −1/2. Homogenize both polynomials to degree four. If an integer divides both homogeneous outputs at a primitive input pair, it is coprime to $`Z`$ because $`F_h(X,Z)\equiv X^4\bmod Z`$. Dehomogenization modulo the divisor and the following polynomial identity then show it divides 433.
```math
(48x^2+8x-1)F(x)+(-12x^3+x^2+108)G(x)=433 .
```
The replay checks all coefficients of this identity before using it. [Müller–Stoll, equations (2.1) and (2.2)](https://www.mathe2.uni-bayreuth.de/stoll/papers/ellheights-arXiv-v2.pdf#page=3)

Put $`M=\max(|X|,|Z|)`$. Both outputs are bounded above by $`10M^4`$ in absolute value by the sum of their coefficient magnitudes. Their maximum is at least $`M^4/2`$. To see this for $`x=X/Z`$, use $`F(x)\ge x^4`$ for $`x\le-1`$, and $`G(x)\ge1`$ on $`[-1,0]`$ from $`G(x)-1=(x+1)(4x^2-3x+3)`$. On $`[0,1]`$ use $`G(x)\ge4`$, on $`[1,3]`$ use $`G(x)\ge4x^3\ge x^4`$, and for $`x\ge3`$ use $`x^4/2\ge8x+1`$. Homogeneity gives the bound at infinity as well. Cancellation by at most 433 therefore puts each increment of the naive height minus four times the previous height in $`[-\log866,\log10]`$. Summing the geometric remainder after $`n`$ doublings gives
```math
h(U)\ \in\ 4^{-n}\left(\log M_n+
                  [-\log866,\log10]/3\right).
```

## 2. Replaying the bounds

**3. Computation.** All projective doublings and subsequent interval operations on rational endpoints are exact. For a logarithm of an integer, extract its binary exponent and bracket the mantissa in $`[1,2]`$ by adjacent multiples of $`2^{-64}`$. At each endpoint $`u`$, use $`z=(u-1)/(u+1)`$ and the first ten terms of $`2\sum_{k\ge0}z^{2k+1}/(2k+1)`$. The remaining positive sum is at most $`2z^{21}/(21(1-z^2))`$. The same bound handles $`\log2`$ and the two logarithms of the increment bounds. The replay adds the increment bounds before forming the pairing determinant, and its ten-doubling regulator interval lies inside the nine-doubling interval. Decimal endpoints below are rounded outward. [Earlier rational logarithm remainder](../cycle-21.md)

| Quantity | Enclosure or allowances |
| --- | --- |
| Basis heights $`h(P),h(Q)`$ after nine doublings | [0.463296662812, 0.463308191433] and [0.541474302481, 0.541485831102] |
| Height $`h(P+Q)`$ and off-diagonal pairing after nine doublings | [0.681179050024, 0.681190578648] and [−0.161807486255, −0.161790193322] |
| Real regulator after ten doublings | [0.224690958947, 0.224695253916] |
| Total real Néron period $`\Omega_E`$ | [4.21471019299848436759065578287827552, 4.21471019299848436759065578287827554] |
| Ordinary derivative $`L''(E,1)`$ | [1.875281302837, 1.912699547550] |
| Classical quotient $`L''(E,1)/(2\Omega_E R)`$ | [0.990090312459, 1.009865287279] |

The period comes from the one-real-root elliptic integral, using 120 rational root bisections and twelve geometric and arithmetic mean steps in 45-digit interval arithmetic. Its endpoints include the resulting root, iteration and rounding uncertainty. The derivative uses the full Hasse–Weil L-function in the centre-1 convention. Its two input allowances are 10,913,971,297 divided by $`10^{15}`$ for omitted Fourier terms and 8,888,548,599,958 divided by $`10^{15}`$ for the time tail. Both are added and subtracted before multiplying the integral by twice the rate. They are in addition to the finite interval integration and its outward rounding. The quotient uses the smallest numerator with the largest denominator for its lower bound and the opposite endpoints for its upper bound. [Period calculation and its normalization](the-11-adic-coefficient-and-regulator-of-433a1.md#appendix-replaying-the-two-calculations) · [Derivative inputs and error bounds](second-derivative-of-433a1.md#2-the-computation-and-the-two-error-allowances)

**4. Scope.** The interval has width below 0.020. The torsion order and Tamagawa product both equal 1. If the classical BSD leading-term identity holds, the quotient is the integral order of the Tate–Shafarevich group, and the only possible value is 1. The enclosure supplies neither integrality nor an exact comparison with the group order. For example, it contains 109/110 and 110/109, whose 11-adic valuations are −1 and +1. Thus it cannot determine the 11-adic valuation even if rationality is supplied. [Jetchev–Skinner–Wan, equation (1.1.a)](https://arxiv.org/pdf/1512.06894#page=1) · [Local data for 433.a1](https://www.lmfdb.org/EllipticCurve/Q/433/a/1)

The [replay](../computations/enclose_classical_quotient_433a1.py) recomputes the regulator with the standard library and takes the cited period and derivative brackets as inputs. Changing the constant term of $`F`$ breaks the polynomial identity. Omitting the factor of one half in the pairing moves the quotient outside the interval around 1. Both planted variants are rejected.

```sh
python -B -m computations.enclose_classical_quotient_433a1
python -B -m computations.enclose_classical_quotient_433a1 --fault bezout
python -B -m computations.enclose_classical_quotient_433a1 --fault polarization
```
