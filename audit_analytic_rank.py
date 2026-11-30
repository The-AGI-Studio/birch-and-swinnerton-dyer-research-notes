"""Replay the analytic-rank audit for 389.a1 and a rank-zero control."""

from argparse import ArgumentParser

from mpmath import iv

from compute_l_derivative import (
    CONTROL, TARGET, central_value, coefficients, second_derivative,
)


def split_node(curve, expected_discriminant):
    p, b, c, d = curve
    b2, b4, b6, b8 = 4*b, 2*c, 4*d + 1, b*(4*d + 1) - c*c
    discriminant = -b2**2*b8 - 8*b4**3 - 27*b6**2 + 9*b2*b4*b6
    if discriminant != expected_discriminant:
        raise SystemExit(f"Unexpected discriminant at {p}: {discriminant}")

    # The derivative with respect to y is 2*y + 1, fixing the only possible y.
    y = (p - 1) // 2
    singular_x = [x for x in range(p)
                  if (3*x*x + 2*b*x + c) % p == 0
                  and (y*y + y - x**3 - b*x*x - c*x - d) % p == 0]
    if len(singular_x) != 1:
        raise SystemExit(f"Expected exactly one affine singularity at {p}")
    x, = singular_x
    slopes = [m for m in range(p) if (m*m - (3*x + b)) % p == 0]
    if len(slopes) != 2:
        raise SystemExit(f"Expected two distinct tangent slopes at {p}")
    print(f"p={p}: discriminant {discriminant}, node {(x, y)}, slopes {slopes}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--no-target-coefficients", action="store_true",
                        help="retain only the omitted-coefficient bounds for 389.a1")
    args = parser.parse_args()
    iv.dps = 45
    split_node(TARGET, 389)
    split_node(CONTROL, -(11**5))

    control_rate = 2*iv.pi / iv.sqrt(CONTROL[0])
    control_l1 = central_value(coefficients(CONTROL), control_rate, 2)
    print(f"11a1 L(1): {control_l1}")
    if not (control_l1.a >= iv.mpf("0.25384186085")
            and control_l1.b <= iv.mpf("0.25384186086")):
        raise SystemExit("Rank-zero control missed its independent reference band")

    rate = 2*iv.pi / iv.sqrt(TARGET[0])
    a = [] if args.no_target_coefficients else coefficients(TARGET)
    numeric_l1 = central_value(a, rate, 2)
    if not numeric_l1.a <= 0 <= numeric_l1.b:
        raise SystemExit("Numerical central value excludes the cited exact zero")
    print(f"389.a1 numerical L(1): {numeric_l1}")
    # Exact L(1) = 0 is a mathematical input from the audit, outside this script.
    exact_zero_result, _ = second_derivative(a, rate, iv.mpf(0))
    print(f"389.a1 L''(1), with the cited exact central zero: {exact_zero_result}")
    if not exact_zero_result.a > 0:
        raise SystemExit("Target positivity check failed: the enclosure includes zero")

    numeric_correction_result, _ = second_derivative(a, rate, numeric_l1)
    print(f"389.a1 L''(1), with the numerical central value: {numeric_correction_result}")
    lower, upper = iv.mpf("1.51863297799"), iv.mpf("1.51863302315")
    if not (lower <= numeric_correction_result.a <= exact_zero_result.a
            <= exact_zero_result.b <= numeric_correction_result.b <= upper):
        raise SystemExit("Target enclosures failed the nesting or published endpoint check")


if __name__ == "__main__":
    main()
