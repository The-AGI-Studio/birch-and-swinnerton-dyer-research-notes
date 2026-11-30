"""Replay a finite-field independence certificate for elliptic curve 389.a1."""

from math import gcd


def on_curve(x, y, p):
    return (y * y + y - (x**3 + x**2 - 2 * x)) % p == 0


def all_points(p):
    affine = {(x, y) for x in range(p) for y in range(p) if on_curve(x, y, p)}
    return affine | {None}  # None is the point at infinity.


def double(point, p):
    if point is None:
        return None
    x, y = point
    denominator = (2 * y + 1) % p
    if denominator == 0:
        return None  # Vertical tangent.
    slope = (3 * x**2 + 2 * x - 2) * pow(denominator, -1, p) % p
    x_double = (slope**2 - 1 - 2 * x) % p
    y_double = (slope * (x - x_double) - y - 1) % p
    return x_double, y_double


def reduce_point(point, p):
    x, y = point
    return x % p, y % p


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    p_point, q_point, sum_point = (0, 0), (1, 0), (-2, -1)
    witnesses = (p_point, q_point, sum_point)
    # The horizontal line y=0 meets E at x=0,1,-2. Negation sends y to -1-y.
    require(all(x**3 + x**2 - 2 * x == y**2 + y for x, y in witnesses),
            "a rational witness is off the curve")
    cubic = (4, 4, -8, 1)
    a, b, c, d = cubic
    discriminant = b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d
    require(discriminant == 16 * 389, "unexpected two-division discriminant")
    print(f"Two-division discriminant: {discriminant} = 16 * 389")

    orders = []
    for p, expected_order, expected_in_double in (
        (5, 9, (True, True, True)),
        (11, 16, (False, False, False)),
    ):
        require(discriminant % p != 0, "reduction must be good")
        points = all_points(p)
        doubles = {double(point, p) for point in points}
        require(doubles <= points, "doubling produced an off-curve point")
        orders.append(len(points))
        membership = tuple(reduce_point(point, p) in doubles for point in witnesses)
        require(len(points) == expected_order, f"wrong group order modulo {p}")
        require(membership == expected_in_double, f"wrong coset membership modulo {p}")
        affine_doubles = sorted(doubles - {None})
        print(f"p={p}: order={len(points)}, doubles={len(doubles)}, P,Q,P+Q in 2E: {membership}")
        if p == 11:
            require(affine_doubles == [(3, 5), (6, 4), (6, 6)],
                    "unexpected doubling image modulo 11")
            # The rational tangent at P has slope -2 and gives 2P=(3,5).
            duplicate_sum = reduce_point((3, 5), p)
            require(duplicate_sum == double(p_point, p) and duplicate_sum in doubles,
                    "duplicate-point control failed")
            print(f"p=11: 2E = O and {affine_doubles}")
            print("Control: pair (P,P) fails because P+P lies in 2E.")
    require(gcd(*orders) == 1, "group orders should be coprime")
    residues = [(a*x**3 + b*x*x + c*x + d) % 5 for x in range(5)]
    require(all(residues), "two-division cubic has an unexpected root modulo 5")
    print(f"Two-division cubic values modulo 5 at x=0,1,2,3,4: {residues}")


if __name__ == "__main__":
    main()
