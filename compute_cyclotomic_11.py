"""Compute the T^2 coefficient of the cyclotomic 11-adic L-series of 389.a1."""

from argparse import ArgumentParser
from functools import lru_cache
from math import comb, gcd

from mpmath import iv

CONDUCTOR = 389
P = 11
GAMMA = 12
# Total real Neron period for 389.a1, independently enclosed in Cycle 7.
PERIOD = ("4.98042512171011015064", "4.98042512171011015065")


def trace_389(ell):
    y_counts = [0] * ell
    for y in range(ell):
        y_counts[(y*y + y) % ell] += 1
    return ell - sum(y_counts[(x*x*x + x*x - 2*x) % ell] for x in range(ell))


def fourier_coefficients(limit, conductor=CONDUCTOR, trace_function=trace_389):
    """Coefficients by point counts and the prime-power Euler recurrence."""
    prime = [True] * (limit + 1)
    result = [0] + [1] * limit
    for ell in range(2, limit + 1):
        if not prime[ell]:
            continue
        for multiple in range(ell * ell, limit + 1, ell):
            prime[multiple] = False
        trace = trace_function(ell)
        local_term = 0 if ell == conductor else ell
        power, previous, value = ell, 1, trace
        while power <= limit:
            for n in range(power, limit + 1, power):
                if (n // power) % ell:
                    result[n] *= value
            power *= ell
            previous, value = value, trace * value - local_term * previous
    return result


def projective_key(c, d, conductor=CONDUCTOR):
    """The bottom-row projective class with a final index for infinity."""
    if d % conductor == 0:
        return conductor
    return (c * pow(d, -1, conductor)) % conductor


def small_edges(conductor=CONDUCTOR):
    """Choose small primitive bottom rows, then lift to determinant one."""
    rows = {conductor: (1, 0), 0: (0, 1)}
    for size in range(1, conductor):
        for c in range(1, size + 1):
            for d in range(-size, size + 1):
                if max(c, abs(d)) == size and gcd(c, d) == 1:
                    rows.setdefault(projective_key(c, d, conductor), (c, d))
        if len(rows) == conductor + 1:
            break
    for key, (c, d) in rows.items():
        if c == 0:
            yield key, (1, 0), (0, 1)
            continue
        a = pow(d, -1, c) if c > 1 else 0
        b = (a*d - 1) // c
        yield key, (a, c), (b, d)


def symbol_evaluator(omit_reflection, *, conductor=CONDUCTOR, period=None,
                     coefficient_function=fourier_coefficients,
                     prefix=(1, -2, -2, 2, -3, 4, -5, 0, 1, 6, -4),
                     symbol_scale=4, relation_check=None):
    """Reconstruct a fixed multiple of the real Neron-normalized symbol using enclosures."""
    edges = list(small_edges(conductor))
    denominators = {abs(d) for _, first, second in edges for _, d in (first, second)}
    a = coefficient_function(85 * max(denominators))
    if tuple(a[1:1+len(prefix)]) != prefix:
        raise ValueError("Fourier coefficient control failed")
    if period is None:
        period = iv.mpf(PERIOD)

    @lru_cache(maxsize=None)
    def fourier_grid(m):
        k = 85*m
        ratio = iv.exp(-2*iv.pi / (m*iv.sqrt(conductor)))
        weights = [iv.mpf(0) for _ in range(m)]
        power = ratio
        for n in range(1, k + 1):
            weights[n % m] += a[n] * power / n
            power *= ratio
        cosines = [iv.cos(2*iv.pi*j/m) for j in range(m)]
        # For |a_n| <= 2n the Fourier tail is bounded by a geometric series.
        tail = (2 * power / (1 - ratio)).b
        values = []
        for j in range(m):
            value = sum(weight * cosines[(j*i) % m] for i, weight in enumerate(weights))
            values.append(value + iv.mpf([-tail, tail]))
        return values

    def small_symbol(a, m):
        if not m:
            return 0
        if m < 0:
            a, m = -a, -m
        # At the common height 1/(m sqrt(N)), the other endpoint is v/m,
        # where a*N*v == -1 (mod m). The Fricke eigenvalue is -1.
        v = -pow(a*conductor, -1, m) % m if m > 1 else 0
        grid = fourier_grid(m)
        value = grid[a % m]
        if not omit_reflection:
            value += grid[v]
        scaled = symbol_scale * value / period
        integer = round(float(scaled.mid))
        radius = iv.mpf("0.000001")
        if not (scaled.a > integer - radius and scaled.b < integer + radius):
            raise ValueError(f"Symbol lattice control failed at {a}/{m}: {scaled}")
        return integer

    def evaluations():
        for key, first, second in edges:
            yield key, small_symbol(*first) - small_symbol(*second)

    table = dict(evaluations())
    for key in range(conductor + 1):
        c, d = (1, 0) if key == conductor else (key, 1)
        if table[key] + table[projective_key(d, -c, conductor)] != 0:
            raise ValueError("Manin reversal control failed")
        if table[key] + table[projective_key(d, -c-d, conductor)] + table[projective_key(-c-d, c, conductor)] != 0:
            raise ValueError("Manin triangle control failed")

    if relation_check is not None:
        relation_check(table)

    @lru_cache(maxsize=None)
    def symbol(numerator, denominator):
        # Follow continued-fraction convergents from infinity to the cusp.
        u, v = numerator % denominator, denominator
        older_num, older_den, last_num, last_den = 0, 1, 1, 0
        total = 0
        while v:
            q, remainder = divmod(u, v)
            num, den = q*last_num + older_num, q*last_den + older_den
            determinant = num*last_den - den*last_num
            total += table[projective_key(den, determinant*last_den, conductor)]
            older_num, older_den, last_num, last_den = last_num, last_den, num, den
            u, v = v, remainder
        return total

    if symbol(0, 1) != 0 or symbol(1, 11) != small_symbol(1, 11):
        raise ValueError("Direct-cusp control failed")
    print(f"Manin table: {len(table)} edges, largest small denominator {max(denominators)}")
    return symbol


def ordinary_root(modulus, *, prime=P, trace=-4):
    """Hensel-lift the ordinary unit root of X^2 - trace*X + prime."""
    if trace % prime == 0:
        raise ValueError("Ordinary root requested at a nonordinary prime")
    root, precision = trace % prime, prime
    while precision < modulus:
        digit = -((root*root - trace*root + prime) // precision) * pow(2*root - trace, -1, prime)
        root += (digit % prime) * precision
        precision *= prime
    return root


def truncation(symbol, level, symbol_scale=4, *, prime=P, trace=-4, degree=2):
    """Return coefficients through degree d<p, modulo p^(level-1)."""
    if not 0 <= degree < prime:
        raise ValueError("Requested degree exceeds the stated precision bound")
    modulus, conductor = prime ** (level - 1), prime ** level
    inverse = pow(ordinary_root(modulus, prime=prime, trace=trace), -1, modulus)
    multiplier = pow(inverse, level, modulus) * pow(symbol_scale, -1, modulus)
    exponents = {pow(prime + 1, j, conductor): j for j in range(modulus)}
    coefficients = [0] * (degree + 1)
    for a in range(1, conductor):
        if a % prime == 0:
            continue
        # Remove the Teichmuller factor by taking the (p-1)st power.
        j = exponents[pow(a, prime - 1, conductor)] * pow(prime - 1, -1, modulus) % modulus
        mass = multiplier * (symbol(a, conductor) - inverse * symbol(a, conductor // prime))
        for d in range(degree + 1):
            coefficients[d] += mass * comb(j, d)
    return tuple(value % modulus for value in coefficients)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--omit-reflection", action="store_true",
                        help="deliberately break the Fourier reconstruction")
    options = parser.parse_args()
    iv.dps = 45
    try:
        symbol = symbol_evaluator(options.omit_reflection)
        for a in range(1, P):
            if sum(symbol(a + j*P, P*P) for j in range(P)) != -4*symbol(a, P) - symbol(0, 1):
                raise ValueError("Exact Hecke distribution control failed")
        previous = None
        for level in (2, 3, 4):
            precision = P ** (level - 1)
            current = truncation(symbol, level)
            if previous and tuple(x % (precision // P) for x in current) != previous:
                raise ValueError("Adjacent precision check failed")
            print(f"mod {precision}: coefficients (1,T,T^2) = {current}", flush=True)
            previous = current

        # The first three digits are imported from Mazur–Stein–Tate, §4.3.
        regulator_mst = 4 + 7*P + 6*P**2
        logarithm_over_p = 1 - P*pow(2, -1, precision) + P**2*pow(3, -1, precision)
        regulator = regulator_mst * pow(logarithm_over_p, -2, precision) % precision
        euler = (1 - pow(ordinary_root(precision), -1, precision))**2 % precision
        product = euler * regulator % precision
        ratio = current[2] * pow(product, -1, precision) % precision
        print(f"mod {precision}: Euler={euler}, regulator={regulator}, product={product}, ratio={ratio}")
    except ValueError as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
