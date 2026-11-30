"""Replay the Cycle 11 contribution from t=65/64 to t=66/64."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product

from certify_derivative_389 import (
    PANELS_PER_UNIT, SCALE, TARGET, coefficients, fixed_bounds, log_unit_bounds,
    multiply, q_bounds, rate_bounds, require, series_bounds,
)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--inward", action="store_true",
                        help="floor the final upper endpoint instead of taking its ceiling")
    args = parser.parse_args()

    rate = rate_bounds(TARGET[0])
    q_initial = q_bounds(rate, 1)
    step = q_bounds(rate, Q(1, PANELS_PER_UNIT))
    q_left = multiply(q_initial, step)
    q_right = multiply(q_left, step)
    q_cell = (q_right[0], q_left[1])
    log_left = fixed_bounds(*log_unit_bounds(Q(65, PANELS_PER_UNIT)))
    log_right = fixed_bounds(*log_unit_bounds(Q(66, PANELS_PER_UNIT)))
    log_cell = (log_left[0], log_right[1])

    coeff = coefficients(TARGET)
    polynomial = series_bounds(coeff, q_cell)
    log_squared = multiply(log_cell, log_cell)
    corners = [a*b for a, b in product(log_squared, polynomial)]
    raw_lower, raw_upper = min(corners), max(corners)
    lower, upper = multiply(log_squared, polynomial)
    if args.inward:
        upper = raw_upper // SCALE

    print(f"q at 1 and step: {q_initial}, {step}")
    print(f"q endpoints: {q_left}, {q_right}")
    print(f"log endpoints: {log_left}, {log_right}")
    print(f"q and log cell intervals: {q_cell}, {log_cell}")
    print(f"Coefficients: {coeff}")
    print(f"Polynomial and squared log: {polynomial}, {log_squared}")
    print(f"Unrounded corners: {raw_lower}, {raw_upper}")
    denominator = SCALE * PANELS_PER_UNIT
    print(f"Cell contribution: [{lower}, {upper}] / {denominator}")

    miss = raw_upper - upper * SCALE
    require(miss <= 0, f"Upper corner excluded by {miss} units at scale {SCALE**2}")
    require(0 <= raw_lower - lower*SCALE < SCALE and 0 <= upper*SCALE - raw_upper < SCALE,
            "Endpoint rounding exceeds one scale unit")
    require((lower, upper) == (-860881370, -212464803),
            "Cell result differs from the Lean replay input and output record")


if __name__ == "__main__":
    main()
