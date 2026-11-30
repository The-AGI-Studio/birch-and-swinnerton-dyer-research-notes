"""Check central vanishing inputs for the prime-conductor curve 433.a1."""

from argparse import ArgumentParser
from math import isqrt, lcm

from check_central_modular_symbols import Q, add_scaled, reduce_symbol, relations
from check_functional_equation_sign import require


# Coefficients of y^2 + a1*x*y + a3*y = x^3 + a2*x^2 + a4*x + a6.
TARGET = (1, 0, 0, 0, 1)
NEGATIVE_SIGN = (0, 0, 1, -1, 0)
NONZERO_CENTRAL_SYMBOL = (0, -1, 1, -10, -20)


def equation(x, y, curve):
    a1, a2, a3, a4, a6 = curve
    return y*y + a1*x*y + a3*y - x**3 - a2*x*x - a4*x - a6


def check_root_number(curve, label):
    a1, a2, a3, a4, a6 = curve
    b2 = a1*a1 + 4*a2
    b4 = a1*a3 + 2*a4
    b6 = a3*a3 + 4*a6
    b8 = a1*a1*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
    discriminant = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
    c4 = b2*b2 - 24*b4
    prime = abs(discriminant)
    require(prime > 3 and all(prime % d for d in range(2, isqrt(prime) + 1)),
            f"{label} needs a prime absolute discriminant above 3")
    require(c4 % prime != 0, f"{label} needs multiplicative reduction")

    inv2 = pow(2, -1, prime)
    nodes = []
    for x in range(prime):
        y = (-(a1*x + a3) * inv2) % prime
        if (a1*y - 3*x*x - 2*a2*x - a4) % prime == 0 and equation(x, y, curve) % prime == 0:
            nodes.append((x, y))
    require(len(nodes) == 1, f"{label} needs one affine node")
    x0, y0 = nodes[0]
    tangent_constant = (3*x0 + a2) % prime
    require((a1*a1 + 4*tangent_constant) % prime != 0,
            f"{label} needs distinct geometric tangents")
    slopes = [m for m in range(prime) if (m*m + a1*m - tangent_constant) % prime == 0]
    local = -1 if slopes else 1
    # The real place contributes -1 and all good finite places contribute +1.
    sign = -local
    print(f"{label}: discriminant={discriminant}, c4={c4}, node=({x0}, {y0}), "
          f"slopes={slopes}, local={local:+d}, global={sign:+d}")
    return prime, sign


def check_central_symbol(level, curve, wrong_trace=False, wrong_certificate=False):
    affine = sum(equation(x, y, curve) % 2 == 0 for x in range(2) for y in range(2))
    measured_trace = 2 - affine  # Include the point at infinity.
    hecke_trace = -2 if wrong_trace else measured_trace
    rows = list(relations(level, hecke_trace))
    pivots, residue, certificate = reduce_symbol(rows, level)
    dimension = level + 1 - len(pivots)
    print(f"level {level}: #E(F_2)={affine + 1}, measured a_2={measured_trace}, "
          f"Hecke a_2={hecke_trace}, symbols={level + 1}, rows={len(rows)}, "
          f"rank={len(pivots)}, dimension={dimension}, residue={residue}",
          flush=True)
    require(dimension == 1, f"level {level} has quotient dimension {dimension}, expected 1")

    scale = lcm(*(value.denominator for value in certificate.values()))
    integer_terms = [(k, int(scale * value)) for k, value in sorted(certificate.items())]
    if wrong_certificate:
        k, coefficient = integer_terms[0]
        integer_terms[0] = k, coefficient + 1
    assembled = {k: scale * value for k, value in residue.items()}
    for k, multiplier in integer_terms:
        add_scaled(assembled, rows[k], multiplier)
    require(assembled == {level: Q(scale)},
            f"recomposed level-{level} certificate differs from the central symbol")
    print(f"level {level}: certificate rows={len(integer_terms)}, integer scale={scale}")
    return residue, integer_terms


def main():
    parser = ArgumentParser(description=__doc__)
    failures = parser.add_mutually_exclusive_group()
    failures.add_argument("--copy-389-trace", action="store_true",
                          help="use the Hecke eigenvalue of 389.a1 in the level-433 rows")
    failures.add_argument("--wrong-certificate", action="store_true",
                          help="add one to an integer multiplier at level 433")
    parser.add_argument("--show-certificate", action="store_true",
                        help="show the level-433 relation indices and integer multipliers")
    args = parser.parse_args()
    level, target_sign = check_root_number(TARGET, "433.a1")
    _, control_sign = check_root_number(NEGATIVE_SIGN, "37.a1")
    require((level, target_sign, control_sign) == (433, 1, -1),
            "expected conductor 433 and opposite global signs")
    target, terms = check_central_symbol(
        level, TARGET, args.copy_389_trace, args.wrong_certificate
    )
    control, _ = check_central_symbol(11, NONZERO_CENTRAL_SYMBOL)
    require(target == {} and control == {11: Q(1)},
            "expected a zero target symbol and a nonzero level-11 symbol")
    if args.show_certificate:
        print("level 433 integer certificate:", terms)


if __name__ == "__main__":
    main()
