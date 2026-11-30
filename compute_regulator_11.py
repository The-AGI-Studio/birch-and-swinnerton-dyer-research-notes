"""Recompute the 389.a1 cyclotomic regulator to three digits without its table."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from math import isqrt

P = 11
MODULUS = P**3
DEGREE = 22
BASIS = ((Q(0), Q(0)), (Q(1), Q(0)))


def power_series_product(left, right):
    return [sum(left[i] * right[n-i] for i in range(n+1)) for n in range(DEGREE+1)]


def unit_inverse(series):
    result = [Q(1, series[0])]
    for n in range(1, DEGREE+1):
        result.append(-sum(series[i]*result[n-i] for i in range(1, n+1))/series[0])
    return result


def formal_curve():
    """Return omega/dt and t^2*x*omega/dt on this minimal model."""
    s = [1]
    for n in range(1, DEGREE+1):
        t2s = s[n-2] if n >= 2 else 0
        cubic = sum(s[i]*s[n-3-i] for i in range(n-2))
        quartic = sum(s[i]*s[n-4-i] for i in range(n-3))
        s.append(t2s + cubic - 2*quartic)
    w = [0, 0, 0] + s[:DEGREE-2]
    # x=t/w, y=-1/w, omega=(2+t*s'/s)/(2-w) dt.
    omega = power_series_product(
        [2] + [(j+2)*s[j] for j in range(1, DEGREE+1)],
        unit_inverse(s),
    )
    omega = power_series_product(omega, unit_inverse([2] + [-value for value in w[1:]]))
    return omega, power_series_product(omega, unit_inverse(s))


def sigma_over_t(c, omega, x_scaled, a1=0):
    """Solve (d/omega)(d log(sigma)/omega)=-(x+c), sigma=t+O(t^3)."""
    if x_scaled[:2] != [1, 0]:
        raise ValueError("Unexpected Laurent principal part")
    integrated = [Q(1), Q(-a1, 2)]
    for n in range(2, DEGREE+1):
        integrated.append(-(x_scaled[n] + c*omega[n-2]) / (n-1))
    # This product is t*d log(sigma)/dt; its constant term is 1.
    logarithm_derivative = power_series_product(integrated, omega)
    if logarithm_derivative[0] != 1:
        raise ValueError("Unexpected logarithmic principal part")
    sigma = [Q(1)]
    for n in range(1, DEGREE+1):
        sigma.append(sum(logarithm_derivative[j]*sigma[n-j] for j in range(1, n+1))/n)
    return sigma


def fit_sigma(formal_series=formal_curve, a1=0):
    omega, x_scaled = formal_series()
    candidates = []
    for c in range(P**2):
        series = sigma_over_t(c, omega, x_scaled, a1)
        if all(value.denominator % P != 0 for value in series):
            candidates.append((c, series))
    if len(candidates) != 1:
        raise ValueError(f"Sigma integrality did not isolate c: {[c for c, _ in candidates]}")
    return candidates[0]


def add(left, right):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    a, b = right
    if x != a:
        slope = (b-y)/(a-x)
    elif y+b == -1:
        return None
    else:
        slope = (3*x*x + 2*x - 2)/(2*y + 1)
    u = slope*slope - 1 - x - a
    return u, slope*(x-u) - y - 1


def multiply_by_16(point, group_add=add):
    for _ in range(4):
        point = group_add(point, point)
    if point is None:
        raise ValueError("Unexpected point at infinity")
    return point


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def logarithm_over_p(unit):
    """log_11(unit)/11 from the first three terms at unit^(p-1)."""
    precision = P * MODULUS
    delta = (pow(unit, P-1, precision) - 1) % precision
    log = sum((-1)**(k+1) * delta**k * pow(k, -1, precision) for k in range(1, 4))
    return (log // P) * pow(P-1, -1, MODULUS) % MODULUS


def on_389_curve(x, y):
    return y*y+y == x*x*x+x*x-2*x


def height(point, sigma, group_add=add, on_curve=on_389_curve):
    x, y = multiply_by_16(point, group_add)
    if not on_curve(x, y):
        raise ValueError("Rational point control failed")
    d = isqrt(x.denominator)
    if d*d != x.denominator or d % P != 0 or y.denominator != d**3:
        raise ValueError("Formal point denominator control failed")
    t = -x/y
    precision = P * MODULUS
    tp = residue(t, precision)
    if tp % P or residue(t/d, P) == 0:
        raise ValueError("Point did not reach the formal group with a unit t/d")
    sigma_over_t_value = sum(residue(sigma[k], precision)*tp**k for k in range(4))
    unit = residue(t/d, precision) * sigma_over_t_value % precision
    return logarithm_over_p(unit) * pow(16, -2, MODULUS) % MODULUS


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--wrong-c", action="store_true", help="use a noncanonical value of c")
    args = parser.parse_args()
    try:
        c, sigma = fit_sigma()
        if args.wrong_c:
            omega, x_scaled = formal_curve()
            sigma = sigma_over_t(c + 1, omega, x_scaled)
            for n, value in enumerate(sigma):
                if value.denominator % P == 0:
                    raise ValueError(f"Sigma integrality failed at t^{n+1}")
            raise ValueError("Planted wrong c escaped the integrality detector")
        print(f"c mod 121 = {c}; admissible residues = 1")
        left, right = BASIS
        h_left, h_right, h_sum = (height(point, sigma) for point in (left, right, add(left, right)))
        aa, bb, ab = -2*h_left % MODULUS, -2*h_right % MODULUS, (h_left + h_right - h_sum) % MODULUS
        determinant = (aa*bb - ab*ab) % MODULUS
        scale = logarithm_over_p(12)
        regulator = determinant * pow(scale, -2, MODULUS) % MODULUS
        print(f"heights mod 1331 = {h_left}, {h_right}, {h_sum}")
        print(f"pairing matrix mod 1331 = [[{aa}, {ab}], [{ab}, {bb}]]")
        print(f"Mazur–Stein–Tate regulator = {determinant} mod 1331")
        print(f"generator 12 regulator = {regulator} mod 1331")
        if determinant != 4 + 7*P + 6*P**2:
            raise ValueError("Independently calculated determinant differs from the published digits")
    except ValueError as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
