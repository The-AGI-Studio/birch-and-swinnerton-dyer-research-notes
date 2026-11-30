"""Enclose the real regulator and classical BSD quotient of 433.a1."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from math import gcd

from certify_derivative_389 import log_unit_bounds, require, show

# Increasing powers of x. The homogeneous denominator also has a factor Z.
F = (-1, -8, 0, 0, 1)
G = (4, 0, 1, 4)
BEZOUT_LEFT = (-1, 8, 48)
BEZOUT_RIGHT = (108, 0, 1, -12)
DISCRIMINANT = 433
PERIOD = (Q("4.21471019299848436759065578287827552"),
          Q("4.21471019299848436759065578287827554"))
DERIVATIVE = (Q("1.875281302837"), Q("1.912699547550"))


def check_cancellation_bound(numerator):
    coefficients = [0] * 7
    for left, right in ((BEZOUT_LEFT, numerator), (BEZOUT_RIGHT, G)):
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                coefficients[i+j] += a*b
    require(coefficients == [DISCRIMINANT] + [0]*6,
            "Duplication Bezout identity failed")


def homogeneous(coefficients, x, z):
    return sum(value * x**degree * z**(4-degree)
               for degree, value in enumerate(coefficients) if value)


def log_integer_bounds(value):
    require(value >= 1, "Expected a positive integer for the height")
    shift = value.bit_length() - 1
    # Keep only a dyadic bracket for the mantissa, avoiding powers of large integers.
    unit = 2**64
    leading, remainder = divmod(value*unit, 2**shift)
    lower, _ = log_unit_bounds(Q(leading, unit))
    _, upper = log_unit_bounds(Q(leading + bool(remainder), unit))
    log2_lo, log2_hi = log_unit_bounds(Q(2))
    return shift*log2_lo + lower, shift*log2_hi + upper


def height_interval(initial_x, doublings):
    x, z = initial_x, 1
    for _ in range(doublings):
        raw_x = homogeneous(F, x, z)
        raw_z = homogeneous(G, x, z)
        require(raw_z != 0, "Unexpected point at infinity")
        # The checked Bezout identity bounds the actual gcd by a divisor of 433
        # whenever the input pair is primitive. This keeps each output primitive.
        divisor = gcd(DISCRIMINANT, raw_x, raw_z)
        x, z = raw_x // divisor, raw_z // divisor
    lo, hi = log_integer_bounds(max(abs(x), abs(z)))
    scale = 4**doublings
    _, log_lower_loss = log_integer_bounds(2*DISCRIMINANT)
    _, log_upper_gain = log_integer_bounds(10)
    return (lo - log_lower_loss/3)/scale, (hi + log_upper_gain/3)/scale


def regulator(doublings, omit_polarization_half):
    p, q, s = (height_interval(x, doublings) for x in (0, -1, 1))
    require(p[0] > 0 and q[0] > 0, "The basis heights must be positive")
    factor = 1 if omit_polarization_half else 2
    pairing = (s[0]-p[1]-q[1])/factor, (s[1]-p[0]-q[0])/factor
    squared = [endpoint**2 for endpoint in pairing]
    square_lo = Q(0) if pairing[0] <= 0 <= pairing[1] else min(squared)
    determinant = p[0]*q[0] - max(squared), p[1]*q[1] - square_lo
    return p, q, s, pairing, determinant


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--fault", choices=("bezout", "polarization"),
                        help="change the duplication numerator or omit half in polarization")
    args = parser.parse_args()
    check_cancellation_bound(F if args.fault != "bezout" else (1,) + F[1:])
    p, q, s, pairing, reg = regulator(9, args.fault == "polarization")
    show("h(P)", p, 12)
    show("h(Q)", q, 12)
    show("h(P+Q)", s, 12)
    show("Off-diagonal pairing", pairing, 12)
    show("Real regulator", reg, 12)
    require(reg[0] > 0, "The pairing determinant must be positive")
    reg10 = regulator(10, args.fault == "polarization")[-1]
    require(reg[0] <= reg10[0] <= reg10[1] <= reg[1],
            "The ten-doubling regulator bracket must fit inside the nine-doubling bracket")
    show("Real regulator (10 doublings)", reg10, 12)
    quotient = (DERIVATIVE[0] / (2*PERIOD[1]*reg10[1]),
                DERIVATIVE[1] / (2*PERIOD[0]*reg10[0]))
    show("Classical quotient", quotient, 12)
    require(-(-quotient[0].numerator // quotient[0].denominator)
            == quotient[1].numerator // quotient[1].denominator == 1,
            "The computed interval does not isolate integer 1")
    require(quotient[1]-quotient[0] < Q("0.020"), "Quotient width is not below 0.020")
    print("The only integer in the enclosure is 1.")


if __name__ == "__main__":
    main()
