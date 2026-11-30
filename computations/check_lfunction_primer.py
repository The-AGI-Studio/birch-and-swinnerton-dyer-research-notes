"""Replay the two finite checks in the L-function primer."""

from argparse import ArgumentParser
from math import factorial

from check_389a1 import all_points
from check_functional_equation_sign import require


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--nonzero-constant", action="store_true",
        help="add one to the Taylor model without changing its second derivative",
    )
    args = parser.parse_args()

    points = all_points(2)
    require(points == {(0, 0), (0, 1), (1, 0), (1, 1), None}, "wrong reduction at 2")
    trace = 2 + 1 - len(points)
    require(trace == -2, "wrong a_2")
    print(f"#E(F_2)={len(points)}, a_2={trace}, Euler denominator=1+2X+2X^2")

    coefficients = (int(args.nonzero_constant), 0, 3, 1)
    second_derivative = factorial(2) * coefficients[2]
    order = next(index for index, coefficient in enumerate(coefficients) if coefficient)
    print(f"Taylor model: second derivative={second_derivative}, order={order}")
    require(order == 2, f"the supposed double zero has order {order}")


if __name__ == "__main__":
    main()
