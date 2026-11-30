"""Check finite inputs for the Stein–Wuthrich theorem on 433.a1 at 11."""

from argparse import ArgumentParser
from math import isqrt

from check_central_vanishing_433a1 import TARGET, check_root_number, equation
from check_functional_equation_sign import require


def point_count(prime):
    return 1 + sum(
        equation(x, y, TARGET) % prime == 0
        for x in range(prime)
        for y in range(prime)
    )


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--supersingular-control", action="store_true",
        help="replace 11 with the good supersingular prime 89",
    )
    args = parser.parse_args()
    prime = 89 if args.supersingular_control else 11

    conductor, sign = check_root_number(TARGET, "433.a1")
    require(conductor == 433 and sign == 1, "expected the split node at 433")
    require(5 <= prime < 1000 and all(prime % d for d in range(2, isqrt(prime) + 1)),
            "Stein–Wuthrich's prime range failed")
    require(conductor % prime != 0, f"reduction at {prime} is not good")
    order = point_count(prime)
    trace = prime + 1 - order
    require((order, trace) == ((90, 0) if args.supersingular_control else (16, -4)),
            "point count or trace differs from the recorded value")
    print(f"p={prime}: #E(F_p)={order}, a_p={trace}")
    require(trace % prime != 0, f"ordinary hypothesis fails at {prime}: a_p={trace}")

    auxiliary = 5
    count = point_count(auxiliary)
    auxiliary_trace = auxiliary + 1 - count
    discriminant = (auxiliary_trace**2 - 4 * auxiliary) % prime
    squares = {x*x % prime for x in range(prime)}
    require(count == 10 and auxiliary_trace == -4, "Frobenius at 5 differs from the recorded value")
    require(discriminant == 7 and discriminant not in squares, "Frobenius at 5 is not irreducible")
    print(f"Frobenius at 5: #E(F_5)={count}, a_5={auxiliary_trace}, discriminant mod {prime}={discriminant} (nonsquare)")
    print("Finite hypotheses agree with the cited application at 11.")


if __name__ == "__main__":
    main()
