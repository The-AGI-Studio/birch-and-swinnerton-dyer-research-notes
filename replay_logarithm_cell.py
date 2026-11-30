"""Replay the logarithm endpoints and signed contribution of one integration cell."""

from argparse import ArgumentParser
from fractions import Fraction as Q

from certify_derivative_389 import (
    PANELS_PER_UNIT, SCALE, TARGET, coefficients, fixed_bounds, multiply, q_bounds,
    rate_bounds, require, series_bounds,
)


def log_endpoints(time):
    z = (time - 1) / (time + 1)
    require(0 <= z < 1, "Logarithm argument outside this series range")
    partial = 2 * sum(z**(2*k + 1) / (2*k + 1) for k in range(10))
    tail = 2*z**21 / (21 * (1 - z*z))
    return partial, partial + tail


def alternate_log(time):
    x = time - 1
    require(0 <= x < 1, "Logarithm argument outside the alternating series range")
    partial = sum((-1)**(k-1) * x**k / k for k in range(1, 13))
    return fixed_bounds(partial, partial + x**13 / 13)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--inward", action="store_true",
                        help="plant a defect by flooring the upper logarithm at 66/64")
    args = parser.parse_args()

    times = Q(65, PANELS_PER_UNIT), Q(66, PANELS_PER_UNIT)
    exact_left, exact_right = (log_endpoints(time) for time in times)
    require(exact_left[1] - exact_left[0] < Q(5, 10**46)
            and exact_right[1] - exact_right[0] < Q(9, 10**40),
            "Logarithm truncation budget exceeded")
    genuine_left = fixed_bounds(*exact_left)
    genuine_right = fixed_bounds(*exact_right)
    require((genuine_left, genuine_right) == tuple(alternate_log(time) for time in times),
            "Independent alternating series did not match both grid intervals")
    require(fixed_bounds(*log_endpoints(Q(1))) == (0, 0), "Zero logarithm control differs")
    print("Control: alternate series matched both endpoints and log(1) gave 0")

    right = (genuine_right[0], (exact_right[1] * SCALE).__floor__()) if args.inward else genuine_right
    print(f"Logarithm at 65/64: {genuine_left} / {SCALE}; at 66/64: {right} / {SCALE}")
    require(Q(right[1], SCALE) >= exact_right[0],
            "Upper grid endpoint at 66/64 lies below the positive partial sum")
    require(genuine_left == (15504186535, 15504186536)
            and right == (30771658666, 30771658667), "Logarithm grid intervals differ")

    rate = rate_bounds(TARGET[0])
    step = q_bounds(rate, Q(1, PANELS_PER_UNIT))
    q_left = multiply(q_bounds(rate, 1), step)
    q_right = multiply(q_left, step)
    q_cell = q_right[0], q_left[1]
    require(q_cell == (719984598714, 723577370519), "Exponential cell band differs from Cycle 20")
    polynomial = series_bounds(coefficients(TARGET), q_cell)
    require(polynomial == (-909162462452, -883871288703), "Polynomial band differs from Cycle 17")

    log_cell = genuine_left[0], right[1]
    require(0 <= log_cell[0] <= log_cell[1], "Logarithm band is not nonnegative")
    log_squared = multiply(log_cell, log_cell)
    require(log_squared == (240379800, 946894978), "Squared logarithm band differs")
    contribution = multiply(log_squared, polynomial)
    require(contribution == (-860881370, -212464803), "Cell contribution differs from Cycle 13")
    print(f"Exponential: {q_cell}; polynomial: {polynomial}; squared log: {log_squared}; scale: {SCALE}")
    print(f"Cell contribution: {contribution} / {PANELS_PER_UNIT * SCALE}")


if __name__ == "__main__":
    main()
