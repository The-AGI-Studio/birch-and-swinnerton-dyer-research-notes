"""Check the Taylor-coefficient deduction from the separately supplied inputs."""

from argparse import ArgumentParser
from fractions import Fraction

from replay_derivative_certificate import DISPLAY


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--nonzero-constant", action="store_true",
                        help="keep the same derivative bounds and plant a nonzero constant term")
    args = parser.parse_args()

    derivative_lower, derivative_upper = DISPLAY
    if not 0 < derivative_lower <= derivative_upper:
        raise SystemExit("REJECT: the derivative interval does not certify positivity")

    constant = Fraction(int(args.nonzero_constant))
    linear = Fraction(0)
    quadratic = (derivative_lower / 2, derivative_upper / 2)
    print(f"Quadratic coefficient is in [{quadratic[0]}, {quadratic[1]}].")

    if constant != 0:
        raise SystemExit("REJECT: the constant term is nonzero, so this model has order 0.")
    if linear != 0:
        raise SystemExit("REJECT: the linear term is nonzero, so this model has order 1.")
    print("Taylor-coefficient model: first nonzero index = 2.")


if __name__ == "__main__":
    main()
