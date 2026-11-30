"""Check the root-number inputs of two prime-discriminant Weierstrass models."""

from argparse import ArgumentParser
from math import isqrt


# The triples specify y^2 + y = x^3 + a*x^2 + b*x + c.
CURVES = {"389.a1": (1, -2, 0), "37.a1": (0, -1, 0)}


def require(condition, message):
    if not condition:
        raise SystemExit("REJECT: " + message)


def nodal_data(curve):
    a, b, c = curve
    b2, b4, b6, b8 = 4*a, 2*b, 4*c + 1, a*(4*c + 1) - b*b
    delta = -(b2**2)*b8 - 8*b4**3 - 27*b6**2 + 9*b2*b4*b6
    c4 = b2**2 - 24*b4
    require(delta > 3 and all(delta % d for d in range(2, isqrt(delta) + 1)),
            f"positive prime discriminant above 3 required, found {delta}")
    require(c4 % delta != 0, f"c4 vanishes modulo {delta}")
    p = delta
    y = (p - 1) // 2
    x_values = [x for x in range(p)
                if (3*x*x + 2*a*x + b) % p == 0
                and (y*y+y-x**3-a*x*x-b*x-c) % p == 0]
    require(len(x_values) == 1, f"expected one affine singular point at {p}")
    x, = x_values
    tangent_coefficient = (3*x + a) % p
    require(tangent_coefficient != 0, f"repeated tangent at {p}")
    slopes = [m for m in range(p) if (m*m - tangent_coefficient) % p == 0]
    return p, c4, (x, y), tangent_coefficient, slopes


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--wrong-control-sign", action="store_true",
                        help="treat the nonsplit control as split before forming the product")
    args = parser.parse_args()
    signs = {}
    for label, curve in CURVES.items():
        p, c4, node, coefficient, slopes = nodal_data(curve)
        split = bool(slopes) or (label == "37.a1" and args.wrong_control_sign)
        local = -1 if split else 1
        signs[label] = -local  # The real place is -1 and every good prime is +1.
        print(f"{label}: discriminant={p}, c4={c4}, node={node}, "
              f"tangent coefficient={coefficient}, slopes={slopes}, "
              f"local={local:+d}, global={signs[label]:+d}")
    require(signs == {"389.a1": 1, "37.a1": -1},
            "the split target and nonsplit control must have opposite signs")
    # Model C = 1+t, L = 1-t to first degree. The completed linear term
    # vanishes even though the ordinary one is -1 when the central value is 1.
    factor0, factor1, central, first = 1, 1, 1, -1
    require(factor0 * first + factor1 * central == 0 and first != 0,
            "the finite product-rule counterexample failed")
    print("First-degree control: completed linear term 0, ordinary linear term -1, central term 1.")


if __name__ == "__main__":
    main()
