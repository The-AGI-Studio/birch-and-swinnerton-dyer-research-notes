# Cycle 21 · From logarithm bounds to one cell's contribution

We tested the model that bounds the logarithm at both ends of one slice of the derivative calculation. Two rational calculations matched the rounded logarithm intervals, and combining those bounds with the exponential and polynomial bands recovered the slice's contribution. This checks one slice, while the full derivative still depends on the other slices, the omitted tails and the relation to the L-function.

**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.**

[Problem and literature map](README.md) · [Cycle 11 derivative certificate](cycle-11.md) · [Cycle 13 cell replay](cycle-13.md) · [Cycle 15 real interval argument](cycle-15.md) · [Cycle 20 exponential replay](cycle-20.md) · [Python replay](replay_logarithm_cell.py)

## Bounding the two logarithms

For $`t\geq 1`$ write $`z=(t-1)/(t+1)`$. The ten-term sum $`L`$ and a geometric bound $`R`$ enclose the logarithm.

```math
L=2\sum_{k=0}^{9}\frac{z^{2k+1}}{2k+1},\qquad
R=\frac{2z^{21}}{21(1-z^2)},\qquad
L\leq\log(t)\leq L+R.
```

The omitted terms are nonnegative. Replacing their denominators $`21,23,25,\ldots`$ by 21 leaves a geometric series with ratio $`z^2`$. The two times give $`z=1/129`$ and $`z=1/65`$. The truncation bounds are below $`5/10^{46}`$ and $`9/10^{40}`$, respectively. The floor and ceiling each widen their endpoint by less than one grid unit, $`10^{-12}`$. [NIST logarithm series](https://dlmf.nist.gov/4.6.E4)

The control uses a separate alternating series for $`\log(1+x)`$, with $`x=t-1`$. Its first 12 terms are a lower bound and the next term $`x^{13}/13`$ bounds the remaining error. Both control intervals give the same grid endpoints as the positive series. At $`t=1`$ the positive series gives exactly zero. [NIST alternating logarithm series](https://dlmf.nist.gov/4.6.E1)

## Combining the bands

| Quantity | Lower numerator | Upper numerator | Denominator |
| --- | ---: | ---: | ---: |
| Logarithm at 65/64 | 15504186535 | 15504186536 | 10^12 |
| Logarithm at 66/64 | 30771658666 | 30771658667 | 10^12 |
| Squared logarithm over the cell | 240379800 | 946894978 | 10^12 |
| Exponential over the cell | 719984598714 | 723577370519 | 10^12 |
| Signed polynomial over the cell | −909162462452 | −883871288703 | 10^12 |
| Cell contribution | −860881370 | −212464803 | 64000000000000 |

The logarithm increases over the cell, so its whole-cell enclosure uses the lower endpoint at 65/64 and the upper endpoint at 66/64. The band is positive, so squaring preserves the endpoint order. Combining it with the signed polynomial band needs the minimum and maximum of the corner products. Multiplying by the positive cell width $`1/64`$ bounds this contribution to the reflected-half integral before the overall factor and omitted tails are included. The replay recovers the earlier contribution

```math
\left[\frac{-860881370}{64000000000000},\frac{-212464803}{64000000000000}\right].
```

The interval products allow independent choices from the bands. This is enough to enclose the integrand even though the logarithm and polynomial depend on the same time. [Cycle 11 integral assembly](cycle-11.md) · [Cycle 15 product enclosure](cycle-15.md)

Run `python -B replay_logarithm_cell.py`. The planted failure, `python -B replay_logarithm_cell.py --inward`, floors the logarithm's upper endpoint at 66/64. Its numerator becomes 30771658666, below even the positive partial sum. The script rejects the endpoint with exit status 1 before using it to form the product.
