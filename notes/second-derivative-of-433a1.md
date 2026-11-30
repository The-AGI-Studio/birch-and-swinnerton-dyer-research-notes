# A rational enclosure of the second derivative for 433.a1

We used exact fractions to estimate how quickly the L-function of 433.a1 rises from zero near its centre. The entire interval for its second derivative is positive, even after making separate allowances for omitted coefficients and the infinite part of the integral. With the two previously computed lower zeros and the cited analytic results, this recovers the documented order two for this curve.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

## 1. The function being differentiated

**1. Definition (normalization).** Write $`E:y^2+xy=x^3+1`$. This is the rational curve 433.a1, of conductor 433. Use the ordinary Hasse–Weil function $`L(E,s)=\sum_{n\geq1}a_n n^{-s}`$, including the split multiplicative factor $`(1-433^{-s})^{-1}`$ and normalized by $`a_1=1`$. The centre in this convention is $`s=1`$. Define $`\lambda=2\pi/\sqrt{433}`$ and $`\Lambda(s)=\lambda^{-s}\Gamma(s)L(E,s)`$, where $`\Gamma`$ is Euler's gamma function. [Curve, conductor and local data](https://www.lmfdb.org/EllipticCurve/Q/433/a/1) · [Cremona, equations (2.8.5)–(2.8.6)](https://johncremona.github.io/book/fulltext/chapter2.pdf#page=23) · [Gross, split local factor, equation (2.3)](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=14)

**2. Cited analytic input (split Mellin transform).** Modularity supplies the weight-two newform of level 433 for the nonsingular rational curve in Statement 1. The central-symbol calculation and the split node at 433 give $`L(E,1)=L'(E,1)=0`$ and global sign +1. Cremona's (2.8.5) writes the completion as the Mellin transform of $`\Theta(t)=f(it/\sqrt{433})`$. The split node gives local sign $`-1`$, which is the Fricke eigenvalue at this prime level. The weight-two Fricke transformation gives $`\Theta(1/t)=t^2\Theta(t)`$. Splitting at 1 and substituting the reciprocal variable on the lower interval produces the powers $`t^{s-1}`$ and $`t^{1-s}`$ under the integral on $`[1,\infty)`$. Differentiating twice at 1 gives
```math
J=\int_1^\infty(\log t)^2\sum_{n\geq1}a_ne^{-\lambda nt}\,dt,
\qquad
\Lambda''(1)=2J,\qquad L''(E,1)=2\lambda J.
```
Indeed, the two powers contribute the same square of the logarithm. The lower zeros remove all terms involving derivatives of the completion factor, whose value at 1 is $`1/\lambda`$. The coefficient bound below gives exponential decay in time, also after multiplying by the time powers and logarithms in a fixed small disk about 1. It therefore justifies both differentiations under the integral. [Modularity, Breuil–Conrad–Diamond–Taylor, Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1) · [The two exact lower zeros for 433.a1](../cycle-40.md) · [Cremona, split and completion, §2.8](https://johncremona.github.io/book/fulltext/chapter2.pdf#page=23) · [Cowland Kellock and Dokchitser, Remark 2.2](https://arxiv.org/pdf/2303.07883#page=5)

## 2. The computation and the two error allowances

**3. Computation (the retained coefficients).** Count solutions to the displayed equation over each prime field needed up to 48, including the point at infinity, to get $`a_p=p+1-\#E(\mathbb F_p)`$. All these primes are good for 433.a1. At their powers use $`a_{p^0}=1`$ and $`a_{p^{k+1}}=a_pa_{p^k}-p\,a_{p^{k-1}}`$ for $`k\geq1`$. Use multiplicativity at coprime indices. For example, the four points at 2 give $`a_2=-1`$ and then $`a_4=(-1)^2-2=-1`$. The first 19 coefficients agree with the displayed expansion for 433.a1. The bounds on the integrals use coefficients computed from the equation. [LMFDB, modular invariants and expansion](https://www.lmfdb.org/EllipticCurve/Q/433/a/1) · [Gross, good local factors, equation (2.1)](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=14)

**4. Computation (finite integral).** Retain terms $`1\leq n\leq48`$ on $`1\leq t\leq48`$. There are 3,008 cells of width 1/64. Rational bounds on the arctangent and an integer square root bound $`\lambda`$. At the grid points bound the exponential by Taylor polynomials and the logarithm by its odd-power series with an explicit remainder. The decreasing exponential and increasing logarithm then give an interval on each whole cell. Evaluate the signed polynomial in the exponential by interval Horner arithmetic and multiply the resulting range by the squared logarithm range and the cell width. The grid rounds outward at each endpoint in units of $`10^{-12}`$. The resulting rectangles enclose the integrals directly. [Series estimates and rounding details for the same method](../cycle-11.md#finite-calculation-and-rounding)

**5. Computation (both omitted parts).** At good primes the two Euler roots have absolute value $`\sqrt p`$, so the coefficients at prime powers have absolute value at most $`(k+1)p^{k/2}`$ for exponent $`k`$. The split factor at 433 has prime-power coefficients 1 and satisfies the same bound. Multiplicativity gives $`|a_n|\leq d(n)\sqrt n\leq 2n`$, with $`d(n)`$ the number of positive divisors of $`n`$. Pair divisors below and above the square root for the last inequality. [Gross, Theorem 2.1 and equations (2.1), (2.3)](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=13) · [Local factors, PDF page 14](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=14)

For $`t\geq1`$, use $`0\leq\log t\leq t`$. For a positive rate $`b`$ the integral of $`t^2e^{-bt}`$ from $`A`$ to infinity is $`(e^{-bA}/b)(A^2+2A/b+2/b^2)`$ by integration by parts. Let $`\ell`$ be the lower endpoint for $`\lambda`$, $`q`$ the upper endpoint for $`e^{-\lambda}`$, and $`K=49\ell`$. Applying this identity at $`A=1`$ to the omitted terms $`n\geq49`$ and at $`A=48`$ to all terms $`n\geq1`$ gives the two geometric majorants
```math
B_F=\frac{2}{\ell}\left(1+\frac{2}{K}+\frac{2}{K^2}\right)\frac{q^{49}}{1-q},
\qquad
B_T=\frac{2}{\ell}\left(48^2+\frac{96}{\ell}+\frac{2}{\ell^2}\right)\frac{q^{48}}{1-q^{48}}.
```
In the Fourier estimate, using the time range from 1 all the way to infinity is conservative. In the time estimate the factor $`q^{48}/(1-q^{48})`$ sums over all Fourier indices. Both are bounds on $`J`$ before multiplication by $`2\lambda`$. Round each allowance upward in units of $`10^{-15}`$ and add their sum to the upper finite bound and subtract it from the lower one. [Detailed split of the two errors](../cycle-25.md#from-the-finite-mesh-through-the-tails)

| Quantity | Exact bracket, or outward decimal bracket |
| --- | --- |
| Rate $`\lambda`$ | [0.301950616170765, 0.301950616170780] |
| Exponential at time 1 | [0.739374577135, 0.739374577136] |
| Finite integral | [199307367341174, 202133731702079] divided by 64000000000000 |
| Fourier allowance | 10913971297 divided by 10¹⁵ |
| Time allowance | 8888548599958 divided by 10¹⁵ |
| Whole integral $`J`$ | [3.105278152134588, 3.167239020416240] |

## 3. The positive quadratic term

**6. Computation (ordinary derivative and Taylor coefficient).** The whole integral is positive, so multiply its lower and upper endpoints by twice the respective endpoints of the positive rate interval. With outward rounding this gives
```math
1.875281302837\leq L''(E,1)\leq1.912699547550.
```
The quadratic Taylor coefficient $`L''(E,1)/2!`$ is in [0.9376406514186, 0.9563497737749]. These are ordinary values with no period, regulator or other arithmetic factor divided out. The LMFDB gives approximately 0.94702078086581453 for the quadratic coefficient. That published value was used only for comparison after the calculation. The two lower zeros and positive quadratic coefficient recover the documented analytic order two; the exact arithmetic leading-term identity and the general rank conjecture remain separate. [LMFDB, analytic rank and special value](https://www.lmfdb.org/EllipticCurve/Q/433/a/1) · [Clay's official description](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/)

## Appendix. How to check the arithmetic

From the repository root use `python -B -m computations.enclose_second_derivative_433a1`. The [script](../computations/enclose_second_derivative_433a1.py) uses standard-library integers and fractions with the arithmetic routines from the [389.a1 calculation](../certify_derivative_389.py). The reused parts are the mesh, elementary function estimates, interval evaluation and majorant formulas. The equation, prime field counts, Fourier coefficients, conductor, rate, sign and exact lower vanishings must be supplied for 433.a1. Its finite integral and both numerical allowances are recomputed.

Add `--drop fourier` or `--drop time` to the same command. In each case the named allowance is zero and the program rejects it for falling below its independently recomputed positive majorant. This checks that both omitted regions are covered by the certificate. The controls do not estimate the actual signed errors. The computation supplies the finite arithmetic and bounds, while Statement 2 and the Euler-factor bounds identify the mathematical function that they enclose.
