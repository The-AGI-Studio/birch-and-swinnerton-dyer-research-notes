"""Check what the reported classical quotient interval can imply by itself."""

import argparse
from fractions import Fraction
from math import ceil, floor


def valuation_at_11(value):
    def factors_of_11(integer):
        count = 0
        while integer % 11 == 0:
            integer //= 11
            count += 1
        return count

    return factors_of_11(abs(value.numerator)) - factors_of_11(value.denominator)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--assume-unit",
        action="store_true",
        help="test the false claim that every rational in the interval is an 11-adic unit",
    )
    args = parser.parse_args()

    lower, upper = Fraction("0.99998051651"), Fraction("1.00005239627")
    first_integer, last_integer = ceil(lower), floor(upper)
    if (first_integer, last_integer) != (1, 1):
        raise SystemExit("REJECT: the interval does not have 1 as its unique integer")
    print("Unique integer: 1")

    witnesses = ((Fraction(109999, 110000), -1), (Fraction(110000, 109999), 1))
    for value, expected in witnesses:
        if not lower < value < upper:
            raise SystemExit(f"REJECT: {value} is outside the reported interval")
        actual = valuation_at_11(value)
        if actual != expected:
            raise SystemExit(f"REJECT: {value} has unexpected valuation {actual:+d}")
        print(f"Interior witness {value}: valuation {actual:+d}")
        if args.assume_unit and actual != 0:
            raise SystemExit(f"REJECT: {value} lies inside the interval and is not an 11-adic unit")


if __name__ == "__main__":
    main()
