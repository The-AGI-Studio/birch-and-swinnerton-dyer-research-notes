"""Check the corner enclosure and fixed-grid rounding in one signed Horner replay."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product

from certify_derivative_389 import (
    PANELS_PER_UNIT, SCALE, TARGET, coefficients, decimal, multiply, q_bounds,
    rate_bounds, require, series_bounds,
)


def product_bounds(left, right, paired):
    corners = [x*y for x, y in (zip(left, right) if paired else product(left, right))]
    return min(corners), max(corners)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--paired-corners", action="store_true",
                        help="plant a failure by omitting the cross corners")
    args = parser.parse_args()
    control = product_bounds((-2, 3), (-5, 7), args.paired_corners)
    print(f"Mixed-sign control: {control}")
    require(control[0] <= -15 <= control[1], "Mixed-sign control excludes 3 * (-5) = -15")
    require(control == (-15, 21), "Mixed-sign control must give both exact extrema")
    require(product_bounds((-2, -2), (-5, 7), False) == (-14, 10),
            "Degenerate-interval control failed")
    print("Degenerate-interval control: (-14, 10)")

    rate = rate_bounds(TARGET[0])
    step = q_bounds(rate, Q(1, PANELS_PER_UNIT))
    left = multiply(q_bounds(rate, 1), step)
    right = multiply(left, step)
    grid_q = right[0], left[1]
    exact_q = tuple(Q(value, SCALE) for value in grid_q)
    require(0 <= exact_q[0] <= exact_q[1] < Q(3, 4), "Input is outside [0, 3/4)")

    coeff = coefficients(TARGET)
    grid = 0, 0
    exact = Q(0), Q(0)
    point_inputs = exact_q[0], sum(exact_q) / 2, exact_q[1]
    point_values = [Q(0)] * len(point_inputs)
    budget = worst_widening = Q(0)
    for a in reversed(coeff):
        grid = multiply(tuple(value + a*SCALE for value in grid), grid_q)
        exact = product_bounds(tuple(value + a for value in exact), exact_q, False)
        point_values = [(value + a)*q for value, q in zip(point_values, point_inputs)]
        require(all(exact[0] <= value <= exact[1] for value in point_values),
                "Sampled exact polynomial value escaped the reference interval")
        lower_extra = exact[0] - Q(grid[0], SCALE)
        upper_extra = Q(grid[1], SCALE) - exact[1]
        budget = exact_q[1]*budget + Q(1, SCALE)
        require(0 <= lower_extra <= budget and 0 <= upper_extra <= budget,
                "Grid interval exceeded the step's endpoint rounding budget")
        worst_widening = max(worst_widening, lower_extra, upper_extra)

    require(grid == series_bounds(coeff, grid_q), "Cycle 11 replay mismatch")
    require(grid == (-909162462452, -883871288703), "Cycle 13 polynomial interval mismatch")
    require(budget < Q(4, SCALE), "Finite rounding budget must be below four grid units")
    print(f"Q interval: {grid_q} / {SCALE}")
    print(f"Polynomial interval after {len(coeff)} steps: {grid} / {SCALE}")
    print(f"Max extra endpoint width over all steps <= {decimal(worst_widening, 15, True)}")
    print(f"Final per-endpoint rounding budget <= {decimal(budget, 15, True)} < 4 / {SCALE}")


if __name__ == "__main__":
    main()
