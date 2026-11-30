# The double zero of the L-function of 389.a1

## Abstract

This note reconstructs the documented double zero of the L-function of the elliptic curve 389.a1. Two routes from modularity give the lower zeros, and a separate rational enclosure bounds the second derivative strictly above zero. Cremona and the LMFDB already record this order of vanishing, and the computations below concern this one curve.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution of the Millennium problem is claimed. No human mathematician has checked this note.**

For a first reading, see [the L-function of an elliptic curve and its central zero](notes/the-lfunction-and-its-central-zero.md).

## 1. The curve and the question

Cremona's tables list 389A among the cases of analytic rank two. The LMFDB records the same order for 389.a1 and gives approximately 0.75931650028842677 for its quadratic Taylor coefficient. We reconstruct the known order by separating the exact vanishing of the lower terms from the positive bound on the next term. [1, 2]

**1. Definition (arithmetic normalization).** Let
```math
E:\ y^2+y=x^3+x^2-2x,\qquad P=(0,0),\qquad Q=(1,0).
```
Here 389 is the conductor (see Statement 5), $`L(E,s)=\sum_{n\geq1}a_n n^{-s}`$ is the ordinary Hasse–Weil L-function including the Euler factor at 389, and $`a_1=1`$. Its centre is $`s=1`$. The curve has analytic rank equal to the order of vanishing at this point. Set $`\lambda=2\pi/\sqrt{389}`$ and $`C(s)=\lambda^{-s}\Gamma(s)`$, where $`\Gamma`$ is Euler's gamma function. The completed function is $`\Lambda(s)=C(s)L(E,s)`$.

**2. Cited theorem (modularity).** By Theorem A of Breuil, Conrad, Diamond and Taylor (2001) and their equivalent condition (2), $`L(E,s)=L(f,s)`$ for a normalized weight-two cusp eigenform $`f(z)=\sum_{n\geq1}a_ne^{2\pi inz}`$ whose level is the conductor, 389 by Statement 5. The curve is defined over the rationals and has nonzero discriminant. Comparing the good-prime factors identifies the eigenform's character at each prime other than 389 as trivial. By multiplicativity, its value on each invertible class modulo 389 is 1, since a positive representative factors into primes other than 389. Thus $`f`$ belongs to $`S_2(\Gamma_0(389))`$. The only proper divisor of the level is 1, and level 1 has no weight-two cusp forms, so $`f`$ is a newform. The cusp-form Mellin formula gives holomorphy near the centre. [3, 6]

## 2. The two ways to obtain the lower zeros

**3. Computation (independence of the points).** Substitution puts both points on the curve. The line $`y=0`$ meets it at $`x=0,1,-2`$, and negation is $`(x,y)\mapsto(x,-1-y)`$, so $`P+Q=(-2,-1)`$. At the good primes 5 and 11, the reduction groups have orders 9 and 16. At 11 the image of doubling consists of the point at infinity and $`(3,5),(6,4),(6,6)`$. In particular, the reductions of $`P,Q,P+Q`$ all have nonzero images modulo doubles.

To deduce rational independence, use Silverman's Proposition VII.3.1(b) (1986). At each of these good primes the torsion of order prime to that prime injects into the reduction group. Orders 9 and 16 rule out every prime divisor of rational torsion, including 5 and 11 by reduction at the other prime. A hypothetical nonzero integer relation can then be divided by the common power of two in its coefficients. Reducing the resulting relation at 11 modulo doubles yields one of the three nonzero images above, a contradiction. This proves a lower bound for the rational rank. An upper bound on the rational rank is outside this calculation. [4]

**4a. Cited theorem (analytic orders zero and one).** In the Gross–Zagier–Kolyvagin implication as stated by Wiles, a modular rational elliptic curve whose L-function has order zero or one at 1 has Mordell–Weil rank equal to that order. Wiles states this for the Euler product omitting primes dividing $`2\Delta`$, where $`\Delta`$ is the discriminant of the cubic of a short integral model. Here the change $`X=36x+12,\ Y=216y+108`$ gives $`Y^2=X^3-3024X+46224`$, with cubic discriminant $`389\cdot2^8\cdot3^{12}`$. The omitted primes are 2, 3 and 389. At a good prime the factor restored at 1 is $`(1-a_p/p+1/p)^{-1}=p/\#E(\mathbb F_p)`$. Counting the reduction of the minimal model gives 5 points at 2 and 6 at 3, hence the factors $`2/5`$ and $`3/6`$. At 389 the split multiplicative factor is $`(1-389^{-s})^{-1}`$, with value $`389/388`$ at 1. All three factors are holomorphic and nonzero near 1, so restoring them preserves the order. [5, 9]

**4b. Deduction (the lower zeros via rational points).** Statement 2 supplies modularity. Statement 3 gives rational rank at least two, so 4a excludes analytic orders zero and one. Hence $`L(E,1)=L'(E,1)=0`$.

**5. Computation (the sign).** The integral equation has discriminant 389 and invariant $`c_4=112`$. Its discriminant valuations are 0 or 1, so it is minimal at each prime. Reduction is good away from 389, and at 389 the nonzero residue of $`c_4`$ gives multiplicative reduction and conductor exponent one. Modulo 389 the singular point is $`(299,194)`$. In increments $`u,v`$ about that point, the quadratic part is $`v^2-120u^2`$. Its two slopes are 148 and 241. The node is split because both slopes are in the residue field. The local sign is −1 there, as it is at the real place, and every good prime contributes +1. Thus the completed sign is +1. These local sign rules are those in Cowland Kellock and Dokchitser, Theorem 2.3. Their Remark 2.2 identifies the local sign at 389 with the normalized Atkin–Lehner eigenvalue. At prime level this is the Fricke eigenvalue $`\epsilon_{389}=-1`$. Cremona's (2.8.6) uses $`\Lambda(2-s)=-\epsilon_{389}\Lambda(s)`$, giving the positive sign in the functional equation. [4, 6, 7]

**6a. Computation (the central modular symbol).** A symbol $`[c:d]`$ comes from the bottom row of a determinant-one integral matrix acting on the oriented path from 0 to infinity. Reduce that row projectively modulo 389, with representatives $`[1:k]`$ for $`0\leq k<389`$ and $`[0:1]`$. The latter represents the central path from 0 to infinity. Pair each path with the real part of the integral of $`2\pi i f(z)\,dz`$. Reversal and the triangle relation give the first two row families below. For reflection, $`f(-\overline z)=\overline{f(z)}`$ because the Fourier coefficients are real. Reflection conjugates the differential $`2\pi i f(z)\,dz`$, so the real pairing is unchanged. The fourth row family is $`T_2-a_2`$. Hecke compatibility kills it under the pairing because 2 is a good prime and $`a_2=-2`$, from five points including infinity. In Stein's bottom-row convention the four families are
```math
\begin{aligned}
 &[c:d]+[-d:c],\\
 &[c:d]+[d:-c-d]+[-c-d:c],\\
 &[c:d]-[-c:d],\\
 &[2c:d]+[c:2d]+[2c:c+d]+[c+d:2d]+2[c:d].
\end{aligned}
```
Exact row elimination gives rank 389 in 390 coordinates. It expresses 580 times the central symbol as a combination of 325 relation rows, so appending that symbol leaves the rank unchanged. [6]

**6b. Deduction (the lower zeros via modular symbols and symmetry).** The relation in 6a makes the real integral of the central symbol zero. Cremona's (2.8.7) identifies the negative of the oriented integral with $`L(E,1)`$. This value is real, since the Dirichlet coefficients are real and the conjugation symmetry persists by analytic continuation. Thus $`L(E,1)=0`$. By Statement 5 the completed function is even about 1, giving $`\Lambda'(1)=0`$. Now $`0=C'(1)L(E,1)+C(1)L'(E,1)`$ and $`C(1)=1/\lambda\ne0`$, so $`L'(E,1)=0`$. [6, 7]

## 3. The quadratic term

**7a. Deduction (split Mellin integral).** Cremona's (2.8.5) writes $`\Lambda(s)=\int_0^\infty\Theta(t)t^{s-1}\,dt`$ with $`\Theta(t)=f(it/\sqrt{389})=\sum_{n\geq1}a_ne^{-\lambda nt}`$. The weight-two Fricke transformation with eigenvalue $`-1`$ gives $`\Theta(1/t)=t^2\Theta(t)`$. Splitting at 1 and substituting $`t\mapsto1/t`$ on the lower interval yields
```math
\Lambda(s)=\int_1^\infty\Theta(t)(t^{s-1}+t^{1-s})\,dt.
```
Dokchitser's equation (9) uses the completion with $`(\sqrt{389}/\pi)^s\Gamma(s/2)\Gamma((s+1)/2)`$. Gamma duplication makes it $`2\sqrt{\pi}`$ times the completion in Definition 1, so dividing his split formula by that constant gives the same normalization. [6, 8, 11]

At good primes the Euler roots have magnitude $`\sqrt p`$, and the split factor at 389 has prime-power coefficients 1. The local recurrence and multiplicativity give $`|a_n|\leq d(n)\sqrt n\leq2n`$, with $`d(n)`$ the number of positive divisors. This gives an integrable exponential majorant on $`t\geq1`$, even after two derivatives and uniformly for $`s`$ near 1. Both differentiated powers give the same logarithm squared at 1. The lower zeros remove the other product-rule terms, with $`C(1)=1/\lambda`$. Therefore [9]
```math
J=\int_1^\infty(\log t)^2\sum_{n\geq1}a_ne^{-\lambda nt}\,dt,
\qquad \Lambda''(1)=2J,\qquad L''(E,1)=2\lambda J.
```

**7b. Computation (an enclosure for the ordinary derivative).** Retain $`n\leq48`$ and $`1\leq t\leq48`$. Across 3,008 intervals of width 1/64 the appendix bounds the resulting finite integral. Set $`\ell=318570140966729/10^{15}`$, the lower rate endpoint, $`q=0.727188070493\geq e^{-\lambda}`$, and $`K=49\ell`$. The separate absolute allowances use the majorants
```math
B_F=\frac2\ell\left(1+\frac2K+\frac2{K^2}\right)\frac{q^{49}}{1-q},
\qquad B_T=\frac2\ell\left(48^2+\frac{96}\ell+\frac2{\ell^2}\right)\frac{q^{48}}{1-q^{48}}.
```
To obtain these, use $`|a_n|\leq2n`$ and $`0\leq\log t\leq t`$ on the integration range. For $`b>0`$, integrating $`t^2e^{-bt}`$ on $`[A,\infty)`$ gives $`e^{-bA}(A^2+2A/b+2/b^2)/b`$ by integration by parts. Substitute $`b=\lambda n`$ and bound it below by $`\ell n`$. For the coefficient tail sum over $`n\geq49`$ from $`A=1`$, a time range larger than needed. For the time tail sum over all $`n\geq1`$ from $`A=48`$. Replacing the exponentials by $`q^{nA}`$ gives the two geometric sums displayed above. With both allowances and the enclosed positive rate, Statement 7a gives
```math
1.504711705263\leq L''(E,1)\leq1.532493386416.
```

**8. Proposition (deduction from the cited and computed inputs).** Holomorphy gives a Taylor expansion in $`s-1`$. Statements 4b and 6b each give zero constant and linear terms. Statement 7b gives a positive coefficient $`L''(E,1)/2!`$ in [0.7523558526315, 0.766246693208]. Thus the vanishing order is two. The coefficient here belongs to the ordinary, uncompleted function and has no period or regulator divided out. [10]

## 4. Two checks with pencil and paper

At 5 the right side $`x(x-1)(x+2)`$, in residue order, gives 0, 0, 3, 0, 2. The values of $`y(y+1)`$ are 0, 2, 1, 2, 0. Matching the two lists gives eight affine solutions, then the point at infinity gives nine. To check the sign calculation another way, $`148^2\equiv120\pmod{389}`$ and the other slope is its negative, 241.

Evenness after completion alone would be insufficient to deduce the ordinary derivative zero. With $`t=s-1`$, take $`C=1+t`$ and $`L=1-t`$. Their product $`1-t^2`$ is even, whereas $`L'(1)=-1`$ with differentiation in $`s`$. The product-rule deduction here uses $`L(E,1)=0`$.

## 5. What remains

**9. Question (open).** Does the order of vanishing equal the rational-point rank, and does the leading-term formula hold, for rational elliptic curves of analytic rank at least two? These calculations give an order of vanishing for a single documented curve. The enclosure does not identify an exact value for its leading coefficient or establish the finiteness or exact size of its Tate–Shafarevich group. The general rank assertion and leading-term formula remain the content of the conjecture. [5]

## References

1. J. E. Cremona, *Algorithms for Modular Elliptic Curves*, 2nd ed. (1997), Chapter IV, list of rank-two cases. [PDF, page 4](https://johncremona.github.io/book/fulltext/chapter4.pdf#page=4)
2. L-functions and Modular Forms Database, 389.a1, analytic rank and special value. [Curve record](https://www.lmfdb.org/EllipticCurve/Q/389/a/1)
3. C. Breuil, B. Conrad, F. Diamond and R. Taylor, “On the modularity of elliptic curves over Q”, *J. Amer. Math. Soc.* 14 (2001), Theorem A and equivalent condition (2). [Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1) · [Level equals conductor](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=3) · [Stein, the level-one structure theorem](https://www.wstein.org/msri06/refs/stein-book-on-modular-forms.pdf#page=32)
4. J. H. Silverman, *The Arithmetic of Elliptic Curves* (1986), Remark VII.1.1 (minimality), Proposition VII.3.1(b) (torsion), Proposition VII.5.1 (reduction type), and Appendix C, §16, p. 361 (conductor exponent). [Springer, DOI 10.1007/978-1-4757-1920-8](https://link.springer.com/book/10.1007/978-1-4757-1920-8)
5. A. Wiles, “The Birch and Swinnerton-Dyer Conjecture”, Clay problem description. [Incomplete Euler product, page 2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) · [The theorem for analytic orders zero and one, page 4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4)
6. J. E. Cremona, *Algorithms for Modular Elliptic Curves* (1997), Chapter II, equations (2.8.5)–(2.8.7). W. Stein, *Modular Forms: A Computational Approach* (2007), Theorem 1.44 and the bottom-row and Hecke sections. [Completion](https://johncremona.github.io/book/fulltext/chapter2.pdf#page=23) · [Mellin value](https://johncremona.github.io/book/fulltext/chapter2.pdf#page=24) · [Bottom rows](https://www.wstein.org/books/modform/modform/modular_symbols.html#coset-representatives-and-manin-symbols) · [Hecke action](https://www.wstein.org/books/modform/modform/modular_symbols.html#hecke-operators) · [Pairing](https://www.wstein.org/books/modform/modform/modular_symbols.html#pairing-modular-symbols-and-modular-forms)
7. L. Cowland Kellock and V. Dokchitser, “Root numbers and parity phenomena” (2023 preprint), Definition 2.1, Remark 2.2 and Theorem 2.3. [Definition](https://arxiv.org/pdf/2303.07883#page=4) · [Local signs](https://arxiv.org/pdf/2303.07883#page=5)
8. T. Dokchitser, “Computing special values of motivic L-functions”, *Experiment. Math.* 13 (2004), §2, equation (9). [PDF, page 5](https://arxiv.org/pdf/math/0207280#page=5)
9. B. H. Gross, *Lectures on the Conjecture of Birch and Swinnerton-Dyer*, Lecture 2, Theorem 2.1 and equation (2.3). [Hasse bound](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=13) · [Local factors](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=14)
10. NIST Digital Library of Mathematical Functions, §1.10(i), Taylor's theorem. [Equation 1.10.1](https://dlmf.nist.gov/1.10#E1)
11. NIST Digital Library of Mathematical Functions, [gamma duplication formula (5.5.5)](https://dlmf.nist.gov/5.5#E5).

## Appendix. How the computations were checked

- [Point-count and doubling script](check_389a1.py), [modular-symbol script](check_central_modular_symbols.py) and [sign script](check_functional_equation_sign.py) each use Python's standard library. From the repository root apply `python -B FILE` with the chosen file substituted for `FILE`. For the 325 exact integer multipliers, append `--show-certificate` to the modular-symbol command. For the finite modular-symbol and sign checks in Lean 4.8.0, use `lean CheckCentralModularSymbol.lean` and `lean CheckFunctionalEquationSign.lean`, respectively. [Point arithmetic in Lean](Check389a1.lean) · [Modular symbols in Lean](CheckCentralModularSymbol.lean) · [Sign and coefficients in Lean](CheckFunctionalEquationSign.lean)
- [Derivative computation](replay_derivative_certificate.py). Use `python -B replay_derivative_certificate.py`. The integrand bound is pointwise: the logarithm increases and the exponential decreases on each cell, and interval Horner arithmetic bounds the signed polynomial there. Each grid rounding on the mesh is outward with unit $`10^{-12}`$. No quadrature error is added because each rectangle already brackets the integral on its whole cell. The elementary function estimates use alternating arctangent at 1/5 and 1/239, degree-20 and degree-21 opposite bounds for the decaying exponential, and ten terms of the odd-power logarithm series after scaling its argument to [1,2]. For $`z=(u-1)/(u+1)`$ with $`1\leq u\leq2`$, the logarithm remainder is at most $`2z^{21}/(21(1-z^2))`$. See the [finite bounds and rounding details](cycle-11.md#finite-calculation-and-rounding) and [tail derivation](cycle-25.md#from-the-finite-mesh-through-the-tails).

| Quantity | Values used in the derivative computation |
| --- | --- |
| Rate $`\lambda`$ | [318570140966729, 318570140966746] divided by 10¹⁵ |
| Finite integral | [151387912534730, 153695805100515] divided by 64·10¹² |
| Fourier terms past 48 | Absolute allowance 4346674220 / 10¹⁵ |
| Integration past time 48 | Absolute allowance 3767098495066 / 10¹⁵ |
| Full integral $`J`$ | [2.361664688185870, 2.405268399864833] |

The sum of the two upward-rounded allowances is added to the upper finite endpoint and subtracted from the lower endpoint. The $`J`$ row is rounded outward from those exact endpoints. The flags `--drop fourier` or `--drop time` are rejected because zero is smaller than the respective positive majorant. This tests the allowance comparison. The analytic justification of each majorant is in 7b. The [Taylor dependency script](check_vanishing_dependencies.py) uses the reported interval and the two supplied zeros. `python -B check_vanishing_dependencies.py --nonzero-constant` is rejected because changing the constant to 1 gives order zero despite the same positive second derivative. A clean invocation without the flag checks the conditional arithmetic.

The Lean files check finite formulas or coefficient models. The real Mellin formula, analytic estimates and interpretation of the modular symbols are mathematical inputs as described in the body. A separate Lean check redoes the exact arithmetic transfer from the stored bounds. [Transfer check and command](cycle-26.md)
