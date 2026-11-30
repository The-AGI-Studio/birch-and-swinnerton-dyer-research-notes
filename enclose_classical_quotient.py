"""Enclose the classical BSD quotient for 389.a1 and a rank-zero control."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import zip_longest
from math import gcd

from mpmath import iv

from compute_l_derivative import CONTROL, TARGET, central_value, coefficients, second_derivative

# Polynomials in increasing degree order for the target's x-coordinate duplication.
F = (3, -2, 4, 0, 1)
G = (1, -8, 4, 4)
A = (144, -32, -48)
B = (-43, 40, -4, 12)
DIVISOR_BOUND = 389
DOUBLINGS = 9


def polynomial_product(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a*b
    return result


def check_divisor_certificate():
    total = [a+b for a, b in zip_longest(polynomial_product(A, F),
                                        polynomial_product(B, G), fillvalue=0)]
    if total != [DIVISOR_BOUND] + [0]*6:
        raise ValueError("Duplication Bezout certificate failed")


def homogeneous(coeffs, x, z):
    """Degree-four homogenization; G receives a factor of z."""
    result = 0
    z_power = 1
    for coefficient in reversed(coeffs):
        result = result*x + coefficient*z_power
        z_power *= z
    if len(coeffs) == 4:
        result *= z
    return result


def height_interval(initial_x, doublings):
    x, z = initial_x, 1
    for _ in range(doublings):
        raw_x, raw_z = homogeneous(F, x, z), homogeneous(G, x, z)
        divisor = gcd(raw_x, raw_z)
        if not raw_z or not divisor or DIVISOR_BOUND % divisor:
            raise ValueError("Unexpected projective doubling or cancellation")
        x, z = raw_x // divisor, raw_z // divisor
    scale = 4**doublings
    center = iv.log(max(abs(x), abs(z))) / scale
    lower = (-iv.log(DIVISOR_BOUND) / (3*scale)).a
    upper = (iv.log(17) / (3*scale)).b
    return center + iv.mpf([lower, upper])


def regulator(doublings):
    hp, hq, hs = (height_interval(x, doublings) for x in (0, 1, -2))
    return hp*hq - ((hs - hp - hq) / 2)**2


def rational_interval(value):
    return iv.mpf(value.numerator) / value.denominator


def isolated_root(polynomial, left, right):
    low, high = Fraction(left), Fraction(right)
    low_value = polynomial(low)
    if low_value * polynomial(high) >= 0:
        raise ValueError("Root bracket does not have opposite signs")
    for _ in range(125):
        center = (low + high) / 2
        value = polynomial(center)
        if value == 0:
            return rational_interval(center)
        if value * low_value > 0:
            low, low_value = center, value
        else:
            high = center
    return iv.mpf([rational_interval(low).a, rational_interval(high).b])


def agm(arithmetic, geometric):
    if not (arithmetic.a > 0 and geometric.a > 0):
        raise ValueError("AGM inputs are not certified positive")
    for _ in range(8):
        arithmetic, geometric = (arithmetic + geometric)/2, iv.sqrt(arithmetic*geometric)
    return iv.mpf([geometric.a, arithmetic.b])


def real_period(curve):
    _, b, c, d = curve
    polynomial = lambda x: ((x+b)*x+c)*x + d + Fraction(1, 4)
    b2, b4, b6, b8 = 4*b, 2*c, 4*d+1, b*(4*d+1)-c*c
    discriminant = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
    if curve == TARGET and discriminant == 389:
        r1 = isolated_root(polynomial, -3, -1)
        r2 = isolated_root(polynomial, -1, Fraction(1, 2))
        r3 = isolated_root(polynomial, Fraction(1, 2), 2)
        return 2*iv.pi / agm(iv.sqrt(r3-r1), iv.sqrt(r3-r2))
    if curve == CONTROL and discriminant < 0:
        root = isolated_root(polynomial, 3, 5)
        linear = 3*root+b
        constant = 3*root**2 + 2*b*root+c
        square_root = iv.sqrt(constant)
        return iv.pi / agm(iv.sqrt(square_root), iv.sqrt((2*square_root+linear)/4))
    raise ValueError("Curve or real root configuration is outside the replay")


def run(halve_control_period, doublings):
    check_divisor_certificate()
    iv.dps = 45
    control_period = real_period(CONTROL)
    if halve_control_period:
        control_period /= 2
    control_l = central_value(coefficients(CONTROL), 2*iv.pi/iv.sqrt(CONTROL[0]), 2)
    control_quotient = control_l / control_period  # The rank-zero regulator is 1.
    print(f"11a1 total period: {control_period}")
    print(f"11a1 rank-zero quotient: {control_quotient}")
    if not (control_quotient.a > iv.mpf("0.19999999") and control_quotient.b < iv.mpf("0.20000001")):
        raise ValueError("Rank-zero quotient missed its reference band around 1/5")

    period = real_period(TARGET)
    reg = regulator(doublings)
    rate = 2*iv.pi / iv.sqrt(TARGET[0])
    a = coefficients(TARGET)
    derivative, _ = second_derivative(a, rate, central_value(a, rate, 2))
    if reg.a <= 0 or period.a <= 0 or derivative.a <= 0:
        raise ValueError("Expected positive period, regulator and second derivative")
    quotient = derivative / (2*period*reg)
    print(f"389.a1 total period: {period}")
    print(f"389.a1 regulator ({doublings} doublings): {reg}")
    print(f"389.a1 L''(1): {derivative}")
    print(f"389.a1 classical quotient: {quotient}")
    print(f"389.a1 quotient interval width: {quotient.delta.b}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--halve-control-period", action="store_true",
                        help="break the rank-zero period normalization")
    parser.add_argument("--doublings", choices=(8, 9), type=int, default=DOUBLINGS,
                        help="use eight doublings for a wider comparison interval")
    args = parser.parse_args()
    try:
        run(args.halve_control_period, args.doublings)
    except ValueError as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
