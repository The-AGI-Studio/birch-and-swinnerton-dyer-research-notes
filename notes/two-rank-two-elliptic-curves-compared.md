# Two rank-two elliptic curves side by side

We compared the checks for two elliptic curves whose ranks are recorded as two. Both have central double zeros and the same published conclusion at 11, although their derivative intervals and 11-adic regulators differ. These examples leave the exact complex leading-term comparison and the general conjecture open.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

The ordinary L-function includes every finite Euler factor and has centre 1. The second derivative below is the ordinary derivative, so the quadratic Taylor coefficient is half of it. In the separate cyclotomic computation at 11, both columns use the coordinate $`T=12^{s-1}-1`$ and the total real Néron period of the respective curve.

| Statement | Kind | 389.a1 | 433.a1 | Source and difference |
| --- | --- | --- | --- | --- |
| The chosen curve and its prime conductor | Published data | $`y^2+y=x^3+x^2-2x`$, conductor 389 | $`y^2+xy=x^3+1`$, conductor 433 | [389.a1](https://www.lmfdb.org/EllipticCurve/Q/389/a/1) · [433.a1](https://www.lmfdb.org/EllipticCurve/Q/433/a/1). The minimal models have two and one real components, respectively. |
| The rational-points group has rank two and trivial torsion | Published rank and torsion. Finite independence computation for 389.a1 | Basis $`(0,0),(1,0)`$. Reduction modulo 11 detects independence. | Basis $`(0,1),(-1,1)`$, taken from the curve record. | [Cremona's two-descents](https://johncremona.github.io/book/fulltext/chapter4.pdf#page=4) · [The reduction calculation for 389.a1](../cycle-01.md#computation-on-389a1) · [433.a1 generators and torsion](https://www.lmfdb.org/EllipticCurve/Q/433/a/1). The point-independence calculation here is specific to 389.a1. |
| The central value and first derivative vanish | Exact finite computations with cited analytic interpretation | Zero real central modular symbol and sign +1. There is also a route using the two points and the cited low-rank theorem. | Zero real central modular symbol and sign +1. | [The two routes for 389.a1](../double-zero-of-389a1.md#2-the-two-ways-to-obtain-the-lower-zeros) · [The 433.a1 calculation](../cycle-40.md). The curves have distinct Hecke eigenvalues at 2, −2 and −1. |
| The centre is a double zero | Published result, recovered by the lower zeros and rational enclosures with cited analysis | Ordinary second derivative in [1.504711705263, 1.532493386416]. | Ordinary second derivative in [1.875281302837, 1.912699547550]. | [Cremona's analytic orders](https://johncremona.github.io/book/fulltext/chapter4.pdf#page=4) · [389.a1 enclosure](../double-zero-of-389a1.md#3-the-quadratic-term) · [433.a1 enclosure](second-derivative-of-433a1.md). Both intervals are positive and their endpoints depend on the curve. |
| Lean checks parts of the derivative calculations | Machine-checked arithmetic with analytic inputs cited separately | Checks the two tail allowances and replays selected blocks of cells. | Checks both rounded tail allowances and the arithmetic giving the quadratic Taylor coefficient. | [389.a1 tail arithmetic](../cycle-26.md) · [389.a1 block replay](../cycle-29.md) · [433.a1 Lean calculation](rounding-certificate-for-433a1.md). The checked portions of the real integration differ. |
| At 11 the finite Selmer dimension and full corank are two, with trivial 11-primary Tate–Shafarevich group | Applications of published theorems | Stein–Wuthrich, Theorem 12.3, for the single curve over a large range of primes. | Stein–Wuthrich, Theorem 1.1, for a range of curves and primes that includes this pair. | [389.a1 local checks](../cycle-02.md) · [433.a1 local checks](selmer-group-of-433a1-at-11.md). Both have 16 reduced points and trace −4 at 11. The supersingular controls are 107 and 89, respectively. |
| The quadratic cyclotomic coefficient agrees with the Euler multiplier times the generator-normalized regulator modulo 1331 | Finite-precision 11-adic computation | Coefficient 1252, regulator 851, quotient 1. | Coefficient 985, regulator 307, quotient 1. | [389.a1 coefficient](../cycle-04.md) and [regulator](../cycle-05.md) · [433.a1 comparison](the-11-adic-coefficient-and-regulator-of-433a1.md). The Euler multiplier is 918 for both. |
| Equality in the exact complex leading-term formula | Open in this account | A numerical interval for the normalized real quotient contains 1. | The derivative has a rational enclosure, with no comparable quotient enclosure from these notes. | [389.a1 real quotient](../cycle-07.md) · [Scope of the refined conjecture](what-is-known-in-rank-two.md#3-the-conjectural-identity-and-what-a-real-enclosure-can-tell-us). Neither a real interval nor the 11-adic check supplies the exact complex identity. |

To check the shared Euler factor and the different regulators, run the [comparison replay](../computations/compare_rank_two_curves.py) with Python and mpmath 1.3.0.

```sh
python -B -m computations.compare_rank_two_curves
python -B -m computations.compare_rank_two_curves --swap-regulators
```

The second command deliberately assigns each curve the other's regulator. It exits 1 because for 389.a1 the resulting product is 985 while the separately computed coefficient is 1252.
