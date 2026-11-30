# The double zero of the L-function of 389.a1

## Abstract

This note asks how to check that the L-function of the elliptic curve 389.a1 has a double zero at its centre. Two arguments give the vanishing of the value and slope, and a rational interval makes the second derivative strictly positive. The order of vanishing is already documented by Cremona and the LMFDB, and this is an exposition with reproducible computations for one curve.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution of the Millennium problem is claimed. No human mathematician has checked this note.**

## 1. The curve and the question

Cremona's tables list 389A among the cases of analytic rank two. The LMFDB records the same order for 389.a1 and gives approximately 0.75931650028842677 for its quadratic Taylor coefficient. We reconstruct the known order by separating the exact vanishing of the lower terms from the positive bound on the next term. [1, 2]

**1. Definition (arithmetic normalization).** Let
```math
E:\ y^2+y=x^3+x^2-2x,\qquad P=(0,0),\qquad Q=(1,0).
```
Here 389 is the conductor (see Statement 5), $`L(E,s)=\sum_{n\geq1}a_n n^{-s}`$ is the ordinary Hasse–Weil L-function including the Euler factor at 389, and $`a_1=1`$. Its centre is $`s=1`$. The curve has analytic rank equal to the order of vanishing at this point. Set $`\lambda=2\pi/\sqrt{389}`$ and $`C(s)=\lambda^{-s}\Gamma(s)`$, where $`\Gamma`$ is Euler's gamma function. The completed function is $`\Lambda(s)=C(s)L(E,s)`$.

**2. Cited theorem (modularity).** Breuil, Conrad, Diamond and Taylor, Theorem A (2001), give a normalized weight-two cusp eigenform with the same L-function for every elliptic curve over the rationals. Here the coefficients are rational and the discriminant is the nonzero integer 389. The completed function is holomorphic near 1 by the cusp-form Mellin formula. [3, 6, 8]

## 2. The two ways to obtain the lower zeros

**3. Computation (independence of the points).** Substitution puts both points on the curve. The line $`y=0`$ meets it at $`x=0,1,-2`$, and negation is $`(x,y)\mapsto(x,-1-y)`$, so $`P+Q=(-2,-1)`$. At the good primes 5 and 11, the reduction groups have orders 9 and 16. At 11 the image of doubling consists of the point at infinity and $`(3,5),(6,4),(6,6)`$. In particular, the reductions of $`P,Q,P+Q`$ all have nonzero images modulo doubles.

To deduce rational independence, use Silverman's Proposition VII.3.1(b) (1986). At each of these good primes the torsion of order prime to that prime injects into the reduction group. Orders 9 and 16 rule out every prime divisor of rational torsion, including 5 and 11 by reduction at the other prime. A hypothetical nonzero integer relation can then be divided by the common power of two in its coefficients. Reducing the resulting relation at 11 modulo doubles yields one of the three nonzero images above, a contradiction. [4]

**4. Cited theorem (analytic orders zero and one).** In the forward Gross–Zagier–Kolyvagin implication as stated in Wiles's Clay description, page 4, a modular elliptic curve over the rationals with analytic order zero or one has Mordell–Weil rank equal to that order. Statement 2 supplies modularity. Statement 3 rules out rational ranks zero and one, hence rules out both analytic orders. This gives $`L(E,1)=L'(E,1)=0`$. [5]

**5. Computation (the sign).** The integral equation has discriminant 389 and invariant $`c_4=112`$. Its discriminant valuations are 0 or 1, so it is minimal at each prime. Reduction is good away from 389, and at 389 the nonzero residue of $`c_4`$ gives multiplicative reduction and conductor exponent one. Modulo 389 the singular point is $`(299,194)`$. In increments $`u,v`$ about that point, the quadratic part is $`v^2-120u^2`$. Its two slopes are 148 and 241. The node is split because both slopes are in the residue field. The local sign is −1 there, as it is at the real place, and every good prime contributes +1. Thus the completed sign is +1. These local sign rules are those in Cowland Kellock and Dokchitser, Theorem 2.3 (2023 preprint). [4, 7]

**6. Computation (the central modular symbol).** A second way to get the lower zeros starts with paths between cusps. At prime level 389 use the projective bottom rows $`[1:k]`$ for $`0\leq k<389`$ and $`[0:1]`$. The latter represents the path from 0 to infinity. Pair a path with the real part of the integral of $`2\pi i f(z)\,dz`$, where $`f`$ is the eigenform of Statement 2. This pairing kills the path reversal, triangle and unsigned reflection relations. It also kills each row from $`T_2-a_2`$, since 2 is a good prime and $`f`$ has eigenvalue $`a_2=-2`$, obtained from five points on the reduction including infinity. The bottom-row action and Hecke compatibility are the ones in Stein's modular-symbol presentation. [6]

Exact row elimination expresses 580 times the central symbol as a combination of 325 relation rows in 390 coordinates. Applying the real integral therefore gives zero. Cremona's equation (2.8.7) identifies the negative of that integral with $`L(E,1)`$ in this orientation. Now Statement 5 gives $`\Lambda(s)=\Lambda(2-s)`$, so $`\Lambda'(1)=0`$. The product rule gives $`0=C'(1)L(E,1)+C(1)L'(E,1)`$, and $`C(1)=1/\lambda\ne0`$. This yields $`L'(E,1)=0`$ using modular symbols and symmetry. [6, 7]

## 3. The quadratic term

**7. Computation (an enclosure for the ordinary derivative).** In the split Mellin formula of Dokchitser, §2, equation (9) (2004), the theta function is $`\sum_{n\geq1}a_n e^{-\lambda nt}`$. The weight is two, there are no pole terms for the cuspidal L-function, and the sign in Statement 5 is positive. The two powers of the integration variable are $`t^{s-1}`$ and $`t^{1-s}`$. Differentiating twice under the integral gives
```math
J=\int_1^\infty(\log t)^2\sum_{n\geq1}a_n e^{-\lambda nt}\,dt,
\qquad \Lambda''(1)=2J,\qquad L''(E,1)=2\lambda J.
```
For justification, the good-prime Euler roots have magnitude $`\sqrt p`$, and the split factor at 389 has prime-power coefficients 1. The local recurrence and multiplicativity give $`|a_n|\leq d(n)\sqrt n\leq 2n`$, where $`d(n)`$ counts divisors. On $`t\geq1`$ this gives an exponential majorant even after two differentiations and throughout a small complex disk about 1. For the last equality use the two lower zeros, which remove the other product-rule terms, and $`C(1)=1/\lambda`$. [8, 9]

The finite integral uses $`n\leq48`$ and $`1\leq t\leq48`$. Bounds on the integrand across each of 3,008 intervals of width 1/64 give the finite range in the appendix. The error budgets there account for the omitted terms and omitted time separately. Including both and multiplying by twice the enclosed rate gives
```math
1.504711705263\leq L''(E,1)\leq1.532493386416.
```

**8. Proposition (deduction from the cited and computed inputs).** Holomorphy gives a Taylor expansion in $`s-1`$. Statements 4 and 6 each give zero constant and linear terms. Statement 7 gives a positive coefficient $`L''(E,1)/2!`$ in [0.7523558526315, 0.766246693208]. Thus the vanishing order is two. The coefficient here belongs to the ordinary, uncompleted function and has no period or regulator divided out. [10]

## 4. Two checks with pencil and paper

At 5 the right side $`x(x-1)(x+2)`$, in residue order, gives 0, 0, 3, 0, 2. The values of $`y(y+1)`$ are 0, 2, 1, 2, 0. Matching the two lists gives eight affine solutions, then the point at infinity gives nine. To check the sign calculation another way, $`148^2\equiv120\pmod{389}`$ and the other slope is its negative, 241.

Evenness after completion alone would be insufficient to deduce the ordinary derivative zero. With $`t=s-1`$, take $`C=1+t`$ and $`L=1-t`$. Their product $`1-t^2`$ is even, whereas $`L'(1)=-1`$ with differentiation in $`s`$. The missing hypothesis is precisely the vanishing of the ordinary constant term.

## 5. What remains

**9. Question (open).** How can one relate the leading coefficient and rational-point rank for general rational elliptic curves of higher rank? These calculations give an order of vanishing for a single documented curve. The enclosure does not identify an exact value for its leading coefficient or establish the finiteness or exact size of its Tate–Shafarevich group. The general rank assertion and leading-term formula remain the content of the conjecture. [5]

## References

1. J. E. Cremona, *Algorithms for Modular Elliptic Curves*, 2nd ed. (1997), Chapter IV, list of rank-two cases. [PDF, page 4](https://johncremona.github.io/book/fulltext/chapter4.pdf#page=4)
2. L-functions and Modular Forms Database, 389.a1, analytic rank and special value. [Curve record](https://www.lmfdb.org/EllipticCurve/Q/389/a/1)
3. C. Breuil, B. Conrad, F. Diamond and R. Taylor, “On the modularity of elliptic curves over Q”, *J. Amer. Math. Soc.* 14 (2001), Theorem A. [PDF, page 1](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1)
4. J. H. Silverman, *The Arithmetic of Elliptic Curves* (1986), VII.1.3, VII.3.1(b) and VII.5.1. [Minimality](https://ebooks.karbust.me/Mathematics/Joseph%20H.%20Silverman%20-%20The%20Arithmetic%20of%20Elliptic%20Curves%20%281986%29%20%5B978-1-4757-1920-8%5D.pdf#page=184) · [Torsion](https://ebooks.karbust.me/Mathematics/Joseph%20H.%20Silverman%20-%20The%20Arithmetic%20of%20Elliptic%20Curves%20%281986%29%20%5B978-1-4757-1920-8%5D.pdf#page=188) · [Reduction type](https://ebooks.karbust.me/Mathematics/Joseph%20H.%20Silverman%20-%20The%20Arithmetic%20of%20Elliptic%20Curves%20%281986%29%20%5B978-1-4757-1920-8%5D.pdf#page=192)
5. A. Wiles, “The Birch and Swinnerton-Dyer Conjecture”, Clay problem description, pp. 3–4, theorem for analytic orders zero and one. [PDF, page 4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4)
6. J. E. Cremona, *Algorithms for Modular Elliptic Curves* (1997), Chapter II, equations (2.8.5)–(2.8.7). W. Stein, *Modular Forms: A Computational Approach* (2007), Theorem 1.44 and the bottom-row and Hecke sections. [Completion](https://johncremona.github.io/book/fulltext/chapter2.pdf#page=23) · [Mellin value](https://johncremona.github.io/book/fulltext/chapter2.pdf#page=24) · [Bottom rows](https://www.wstein.org/books/modform/modform/modular_symbols.html#coset-representatives-and-manin-symbols) · [Hecke action](https://www.wstein.org/books/modform/modform/modular_symbols.html#hecke-operators) · [Pairing](https://www.wstein.org/books/modform/modform/modular_symbols.html#pairing-modular-symbols-and-modular-forms)
7. L. Cowland Kellock and V. Dokchitser, “Root numbers and parity phenomena” (2023 preprint), Definition 2.1 and Theorem 2.3. [Definition](https://arxiv.org/pdf/2303.07883#page=4) · [Local signs](https://arxiv.org/pdf/2303.07883#page=5)
8. T. Dokchitser, “Computing special values of motivic L-functions”, *Experiment. Math.* 13 (2004), §2, equation (9). [PDF, page 5](https://arxiv.org/pdf/math/0207280#page=5)
9. B. H. Gross, *Lectures on the Conjecture of Birch and Swinnerton-Dyer*, Lecture 2, Theorem 2.1 and equation (2.3). [Hasse bound](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=13) · [Local factors](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=14)
10. NIST Digital Library of Mathematical Functions, §1.10(i), Taylor's theorem. [Equation 1.10.1](https://dlmf.nist.gov/1.10#E1)

## Appendix. How the computations were checked

- [Point-count and doubling script](check_389a1.py), [modular-symbol script](check_central_modular_symbols.py) and [sign script](check_functional_equation_sign.py) each use Python's standard library. From the repository root apply `python -B FILE` with the chosen file substituted for `FILE`. For the 325 exact integer multipliers, append `--show-certificate` to the modular-symbol command. For the finite modular-symbol and sign checks in Lean 4.8.0, use `lean CheckCentralModularSymbol.lean` and `lean CheckFunctionalEquationSign.lean`, respectively. [Point arithmetic in Lean](Check389a1.lean) · [Modular symbols in Lean](CheckCentralModularSymbol.lean) · [Sign and coefficients in Lean](CheckFunctionalEquationSign.lean)
- [Derivative replay](replay_derivative_certificate.py). Use `python -B replay_derivative_certificate.py`. The integrand bound is pointwise: the logarithm increases and the exponential decreases on each cell, and interval Horner arithmetic bounds the signed polynomial there. Each grid rounding on the mesh is outward with unit $`10^{-12}`$. No quadrature error is added because each rectangle already brackets the integral on its whole cell. The elementary function estimates use alternating arctangent at 1/5 and 1/239, degree-20 and degree-21 opposite bounds for the decaying exponential, and ten terms of the odd-power logarithm series after scaling its argument to [1,2]. For $`z=(u-1)/(u+1)`$ with $`1\leq u\leq2`$, the logarithm remainder is at most $`2z^{21}/(21(1-z^2))`$. See the [finite bounds and rounding details](cycle-11.md#finite-calculation-and-rounding) and [tail derivation](cycle-25.md#from-the-finite-mesh-through-the-tails).

| Quantity | Values used in the derivative replay |
| --- | --- |
| Rate $`\lambda`$ | [318570140966729, 318570140966746] divided by 10¹⁵ |
| Finite integral | [2.365436133355, 2.401496954696] |
| Fourier terms past 48 | Absolute allowance 4346674220 / 10¹⁵ |
| Integration past time 48 | Absolute allowance 3767098495066 / 10¹⁵ |
| Full integral $`J`$ | [2.361664688185870, 2.405268399864833] |

Each tail allowance comes from $`|a_n|\leq2n`$ and $`\log t\leq t`$ for $`t\geq1`$, followed by integrating $`t^2e^{-kt}`$ for positive $`k`$ and summing a geometric majorant. The stored allowances round upward on a $`10^{-15}`$ grid. They are added to the upper finite endpoint and subtracted from the lower endpoint. Omitting either allowance with `--drop fourier` or `--drop time` is rejected. The [Taylor dependency script](check_vanishing_dependencies.py) uses the reported interval and the two supplied zeros. `python -B check_vanishing_dependencies.py --nonzero-constant` is rejected because changing the constant to 1 gives order zero despite the same positive second derivative. A clean invocation without the flag checks the conditional arithmetic.

The Lean files check finite formulas or coefficient models. The real Mellin formula, analytic estimates and interpretation of the modular symbols are mathematical inputs as described in the body. A separate Lean check redoes the exact arithmetic transfer from the stored bounds. [Transfer check and command](cycle-26.md)
