"""Rational Mellin enclosure for the ordinary second derivative of 433.a1."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from math import isqrt

from certify_derivative_389 import (
    END_TIME, PANELS_PER_UNIT, SCALE, TERMS, decimal, log_grid, q_bounds,
    rate_bounds, require, show, tail_bounds, weighted_integral,
)
from check_central_vanishing_433a1 import TARGET, equation


CONDUCTOR = 433
BUDGET_SCALE = 10**15
PREFIX = (1, -1, -2, -1, -4, 2, -3, 3, 1, 4, -4, 2, -5, 3, 8, -1, -3, -1, -4)


def coefficients():
    require(TERMS < CONDUCTOR, "The retained primes must all have good reduction")
    result = [0] + [1] * TERMS
    for prime in range(2, TERMS + 1):
        if any(prime % d == 0 for d in range(2, isqrt(prime) + 1)):
            continue
        affine = sum(equation(x, y, TARGET) % prime == 0
                     for x in range(prime) for y in range(prime))
        trace = prime - affine  # The point at infinity has already been allowed for.
        power, previous, current = prime, 1, trace
        while power <= TERMS:
            for k in range(1, TERMS // power + 1):
                if k % prime:
                    result[k*power] *= current
            power *= prime
            previous, current = current, trace*current - prime*previous
    return tuple(result[1:])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--drop", choices=("fourier", "time"),
                        help="submit a zero allowance for the specified omitted part")
    args = parser.parse_args()

    coeff = coefficients()
    require(coeff[:len(PREFIX)] == PREFIX, "The finite-field counts miss the published prefix")
    inner_rate = rate_bounds(CONDUCTOR)
    rate = (Q(decimal(inner_rate[0], 15, False)), Q(decimal(inner_rate[1], 15, True)))
    require(Q(3, 10) <= rate[0] <= inner_rate[0] <= inner_rate[1] <= rate[1],
            "Rate interval failed")
    q = tuple(Q(endpoint, SCALE) for endpoint in q_bounds(rate, 1))
    require(0 < q[0] <= q[1] < 1, "Invalid exponential interval at time 1")
    show("lambda", rate, 15)
    show("exp(-lambda)", q, 12)
    print("Fourier coefficients:", ", ".join(map(str, coeff)))

    finite = weighted_integral(coeff, inner_rate, log_grid())
    cells = PANELS_PER_UNIT * (END_TIME - 1)
    print(f"Finite integral over {cells} cells, endpoint numerators "
          f"over {SCALE*PANELS_PER_UNIT}: "
          f"[{finite[0]*SCALE*PANELS_PER_UNIT}, {finite[1]*SCALE*PANELS_PER_UNIT}]")
    total = Q(0)
    for name, majorant in zip(("fourier", "time"), tail_bounds(rate[0], q[1])):
        allowance = Q(0) if name == args.drop else Q(decimal(majorant, 15, True))
        require(0 < majorant <= allowance,
                f"Rejected {name} tail: allowance is below the recomputed positive majorant")
        require(allowance - majorant < Q(1, BUDGET_SCALE),
                f"The {name} allowance is wider than one grid unit")
        print(f"{name.capitalize()} allowance: {allowance*BUDGET_SCALE} / {BUDGET_SCALE}")
        total += allowance
    full = finite[0] - total, finite[1] + total
    require(0 < full[0] <= full[1], "The full integral lower endpoint must be positive")
    derivative = 2*rate[0]*full[0], 2*rate[1]*full[1]
    show("Whole integral J", full, 15)
    show("433.a1 ordinary L''(1)", derivative, 12)
    show("433.a1 quadratic Taylor coefficient", tuple(bound/2 for bound in derivative), 13)


if __name__ == "__main__":
    main()
