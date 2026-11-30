"""Replay the cyclotomic coefficient and regulator of 433.a1 at 11."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import partial

from mpmath import iv

from check_central_modular_symbols import relations
from check_central_vanishing_433a1 import TARGET, equation
from compute_cyclotomic_11 import (
    GAMMA, P, fourier_coefficients, ordinary_root, projective_key, symbol_evaluator, truncation,
)
from compute_regulator_11 import (
    DEGREE, MODULUS, fit_sigma, height, logarithm_over_p, power_series_product,
    sigma_over_t, unit_inverse,
)
from computations.enclose_second_derivative_433a1 import PREFIX

CONDUCTOR = 433
BASIS = ((Q(0), Q(1)), (Q(-1), Q(1)))
SYMBOL_SCALE = 2


def require(condition, message):
    if not condition:
        raise ValueError(message)


def trace_433(ell):
    if ell == 2:
        return 2 - sum(equation(x, y, TARGET) % 2 == 0 for x in range(2) for y in range(2))
    # The number of y-values equals the number of square roots of x^2+4(x^3+1).
    square_roots = [0] * ell
    for y in range(ell):
        square_roots[y*y % ell] += 1
    return ell - sum(square_roots[(4*x**3 + x*x + 4) % ell] for x in range(ell))


def real_period():
    # After completing the square: F(x)=x^3+x^2/4+1, with one real root e.
    def polynomial(x):
        return x**3 + x*x/4 + 1

    lower, upper = Q(-2), Q(-1)
    require(polynomial(lower) < 0 < polynomial(upper), "The real root is not bracketed")
    for _ in range(120):
        midpoint = (lower + upper)/2
        if polynomial(midpoint) < 0:
            lower = midpoint
        else:
            upper = midpoint

    def interval_fraction(value):
        return iv.mpf(value.numerator) / value.denominator

    e = iv.mpf([interval_fraction(lower).a, interval_fraction(upper).b])
    b = 3*e + iv.mpf(1)/4
    c = 3*e**2 + e/2
    sqrt_c = iv.sqrt(c)
    k_squared = (2 - b/sqrt_c)/4
    require(0 < k_squared.a and k_squared.b < 1, "Elliptic-integral parameter outside (0,1)")
    arithmetic, geometric = iv.mpf(1), iv.sqrt(1 - k_squared)
    for _ in range(12):
        arithmetic, geometric = (arithmetic + geometric)/2, iv.sqrt(arithmetic*geometric)
    agm = iv.mpf([geometric.a, arithmetic.b])
    omega = iv.pi / (iv.sqrt(sqrt_c)*agm)
    published_checks = iv.mpf(["4.214", "4.215"])
    # The check below uses a deliberately broad interval to guard the factor of two.
    require(omega.a > published_checks.a and omega.b < published_checks.b,
            f"Real Neron period normalization failed: {omega}")
    return omega


def check_manin_rows(table):
    values = [table[projective_key(1, k, CONDUCTOR)] for k in range(CONDUCTOR)]
    values.append(table[projective_key(0, 1, CONDUCTOR)])
    for index, row in enumerate(relations(CONDUCTOR, -1)):
        require(sum(value*values[k] for k, value in row.items()) == 0,
                f"Manin row {index} rejected this symbol table")
    print("All 1736 exact Manin rows vanish on the symbol table.")


def formal_433():
    # Let w=-1/y and t=-x/y. With s=w/t^3, s=1+t*s+t^6*s^3.
    s = [1]
    for n in range(1, DEGREE + 1):
        cubic = sum(s[i]*s[j]*s[n-6-i-j] for i in range(n-5) for j in range(n-5-i))
        s.append(s[n-1] + cubic)
    inverse_s = unit_inverse(s)
    numerator = power_series_product([(n+2)*value for n, value in enumerate(s)], inverse_s)
    omega = power_series_product(numerator, unit_inverse([2, -1] + [0]*(DEGREE-1)))
    return omega, power_series_product(omega, inverse_s)


def add_433(left, right):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    a, b = right
    if x != a:
        slope = (b-y)/(a-x)
    elif y+b == -x:
        return None
    else:
        slope = (3*x*x-y)/(2*y+x)
    u = slope*slope + slope - x - a
    return u, slope*(x-u) - y - u


def compute_regulator(wrong_sigma):
    c, sigma = fit_sigma(formal_433, a1=1)
    if wrong_sigma:
        c = (c + 1) % P**2
        sigma = sigma_over_t(c, *formal_433(), a1=1)
    for n, coefficient in enumerate(sigma):
        require(coefficient.denominator % P != 0, f"Sigma integrality failed at t^{n+1}")
    require(sigma[1] == Q(1, 2), "Unexpected linear coefficient of sigma/t")
    print(f"Sigma parameter c mod 121 = {c}; admissible residues = 1")
    left, right = BASIS
    points = left, right, add_433(left, right)

    def on_curve(x, y):
        return equation(x, y, TARGET) == 0

    require(all(on_curve(*point) for point in points), "Mordell-Weil input is off the curve")
    h_left, h_right, h_sum = (height(q, sigma, add_433, on_curve) for q in points)
    aa, ab, bb = (-2*h_left) % MODULUS, (h_left + h_right - h_sum) % MODULUS, (-2*h_right) % MODULUS
    determinant = (aa*bb - ab*ab) % MODULUS
    regulator = determinant * pow(logarithm_over_p(GAMMA), -2, MODULUS) % MODULUS
    print(f"Heights mod 1331 = {h_left}, {h_right}, {h_sum}")
    print(f"Mazur-Stein-Tate pairing matrix mod 1331 = [[{aa}, {ab}], [{ab}, {bb}]]")
    print(f"Mazur-Stein-Tate regulator = {determinant} mod 1331")
    print(f"Generator 12 regulator = {regulator} mod 1331")
    return regulator


def compute_coefficient(omit_reflection):
    require(trace_433(P) == -4 and trace_433(CONDUCTOR) == 1, "Euler factors differ from the curve")
    iv.dps = 45
    period = real_period()
    print(f"Real Neron period: {period}")
    symbol = symbol_evaluator(omit_reflection, conductor=CONDUCTOR, period=period,
                              coefficient_function=partial(fourier_coefficients, conductor=CONDUCTOR,
                                                           trace_function=trace_433),
                              prefix=PREFIX, symbol_scale=SYMBOL_SCALE, relation_check=check_manin_rows)
    for a in range(1, P):
        require(sum(symbol(a + j*P, P*P) for j in range(P)) == -4*symbol(a, P) - symbol(0, 1),
                "Hecke distribution failed")
    previous = None
    for level in (2, 3, 4):
        precision = P**(level - 1)
        current = truncation(symbol, level, SYMBOL_SCALE)
        if previous is not None:
            require(tuple(value % (precision // P) for value in current) == previous,
                    "Adjacent precision check failed")
        print(f"mod {precision}: coefficients (1,T,T^2) = {current}")
        previous = current
    return current[2]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--fault", choices=("reflection", "sigma"))
    args = parser.parse_args()
    try:
        regulator = compute_regulator(args.fault == "sigma")
        coefficient = compute_coefficient(args.fault == "reflection")
        alpha = ordinary_root(MODULUS)
        euler = (1 - pow(alpha, -1, MODULUS))**2 % MODULUS
        product = euler * regulator % MODULUS
        print(f"mod 1331: alpha={alpha}, Euler={euler}, Euler times regulator={product}")
        if product % P:
            ratio = coefficient * pow(product, -1, MODULUS) % MODULUS
            print(f"Quadratic coefficient / (Euler times regulator) = {ratio} mod 1331")
        else:
            print("The product is not a unit; this residue does not support unit division.")
    except ValueError as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
