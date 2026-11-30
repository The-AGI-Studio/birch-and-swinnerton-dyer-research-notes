"""Rational bounds for the positive second derivative of 389.a1."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from math import isqrt


TARGET = (389, 1, -2, 0)
CONTROL = (11, -1, -10, -20)
TERMS = 48
END_TIME = 48
PANELS_PER_UNIT = 64
SCALE = 10**12


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def coefficients(curve):
    conductor, b, c, d = curve
    result = [0] + [1] * TERMS
    for p in range(2, TERMS + 1):
        if any(p % k == 0 for k in range(2, isqrt(p) + 1)):
            continue
        left_counts = Counter((y*y + y) % p for y in range(p))
        affine = sum(left_counts[(x**3 + b*x*x + c*x + d) % p] for x in range(p))
        power, previous, current = p, 1, p - affine
        euler = 0 if conductor % p == 0 else p
        while power <= TERMS:
            for k in range(1, TERMS // power + 1):
                if k % p:
                    result[k*power] *= current
            power *= p
            previous, current = current, current * (p - affine) - euler * previous
    return result[1:]


def arctan_inverse_bounds(n):
    x = Q(1, n)
    lower = sum((-1)**k * x**(2*k + 1) / (2*k + 1) for k in range(16))
    return lower, lower + x**33 / 33


def rate_bounds(conductor):
    low5, high5 = arctan_inverse_bounds(5)
    low239, high239 = arctan_inverse_bounds(239)
    pi_low, pi_high = 16*low5 - 4*high239, 16*high5 - 4*low239
    root = isqrt(conductor * SCALE**2)
    return 2*pi_low / Q(root + 1, SCALE), 2*pi_high / Q(root, SCALE)


def fixed_bounds(lower, upper):
    return lower.numerator * SCALE // lower.denominator, -(-upper.numerator * SCALE // upper.denominator)


def multiply(left, right):
    products = [a*b for a in left for b in right]
    return min(products) // SCALE, -(-max(products) // SCALE)


def exp_negative_bounds(x):
    term = total = Q(1)
    for k in range(1, 21):
        term *= -x/k
        total += term
    return total - term*x/21, total


def q_bounds(rate, time):
    return fixed_bounds(exp_negative_bounds(rate[1]*time)[0],
                        exp_negative_bounds(rate[0]*time)[1])


def log_unit_bounds(u):
    z = (u - 1) / (u + 1)
    lower = 2 * sum(z**(2*k + 1) / (2*k + 1) for k in range(10))
    return lower, lower + 2*z**21 / (21 * (1 - z*z))


def log_grid():
    log2 = log_unit_bounds(Q(2))
    result = []
    for k in range(PANELS_PER_UNIT, END_TIME * PANELS_PER_UNIT + 1):
        t = Q(k, PANELS_PER_UNIT)
        shift = (k // PANELS_PER_UNIT).bit_length() - 1
        lower, upper = log_unit_bounds(t / 2**shift)
        result.append(fixed_bounds(shift*log2[0] + lower, shift*log2[1] + upper))
    return result


def series_bounds(coeff, q):
    lower = upper = 0
    for a in reversed(coeff):
        lower, upper = multiply((lower + a*SCALE, upper + a*SCALE), q)
    return lower, upper


def tail_bounds(rate_low, q_high):
    # Majorants for one reflected-half integral, using (log t)^2 <= t^2.
    k = rate_low * (TERMS + 1)
    fourier = (2/rate_low * (1 + 2/k + 2/k**2)
               * q_high**(TERMS + 1) / (1 - q_high))
    time = (2/rate_low * (END_TIME**2 + 2*END_TIME/rate_low + 2/rate_low**2)
            * q_high**END_TIME / (1 - q_high**END_TIME))
    return fourier, time


def weighted_integral(coeff, rate, logs):
    q = q_bounds(rate, 1)
    step = q_bounds(rate, Q(1, PANELS_PER_UNIT))
    lower_sum = upper_sum = 0
    for left, right in zip(logs, logs[1:]):
        next_q = multiply(q, step)
        log_cell = (left[0], right[1])
        polynomial = series_bounds(coeff, (next_q[0], q[1]))
        lower, upper = multiply(multiply(log_cell, log_cell), polynomial)
        lower_sum += lower
        upper_sum += upper
        q = next_q
    scale = SCALE * PANELS_PER_UNIT
    return Q(lower_sum, scale), Q(upper_sum, scale)


def central_value_bounds(coeff, q):
    q_low, q_high = (Q(endpoint, SCALE) for endpoint in q)
    lower = upper = Q(0)
    for n, a in enumerate(coeff, 1):
        endpoints = (Q(2*a, n) * q_low**n, Q(2*a, n) * q_high**n)
        lower += min(endpoints)
        upper += max(endpoints)
    tail = 4*q_high**(TERMS + 1) / (1 - q_high)
    return lower - tail, upper + tail


def decimal(value, places, upward):
    scale = 10**places
    scaled = value * scale
    rounded = -(-scaled.numerator // scaled.denominator) if upward else scaled.numerator // scaled.denominator
    whole, remainder = divmod(abs(rounded), scale)
    sign = "-" if rounded < 0 else ""
    return f"{sign}{whole}.{remainder:0{places}d}"


def show(label, bounds, places):
    print(f"{label}: [{decimal(bounds[0], places, False)}, "
          f"{decimal(bounds[1], places, True)}]")


def certify(curve, logs):
    rate = rate_bounds(curve[0])
    q = q_bounds(rate, 1)
    q_upper = Q(q[1], SCALE)
    require(Q(3, 10) <= rate[0] <= rate[1] and 0 < q[0] <= q[1] and q_upper <= Q(3, 4),
            "Rate or exponential outside the uniform tail hypotheses")
    fourier, time = tail_bounds(rate[0], q_upper)
    require(fourier < Q(1, 40_000) and time < Q(1, 50), "Uniform tail budgets exceeded")
    coeff = coefficients(curve)
    require(coeff[0] == 1, "Invalid first Fourier coefficient")
    finite = weighted_integral(coeff, rate, logs)
    entire = finite[0] - fourier - time, finite[1] + fourier + time
    print(f"N={curve[0]}")
    show("  rate", rate, 12)
    show("  q at t=1", tuple(Q(endpoint, SCALE) for endpoint in q), 12)
    show("  finite integral", finite, 12)
    print(f"  Fourier tail < {decimal(fourier, 12, True)}")
    print(f"  time tail < {decimal(time, 12, True)}")
    show("  infinite integral", entire, 12)
    return coeff, rate, q, entire


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--broken-bound", action="store_true",
                        help="submit the false lower-bound certificate L''(1) >= 2")
    args = parser.parse_args()
    uniform = tail_bounds(Q(3, 10), Q(3, 4))
    require(uniform[0] < Q(1, 40_000) and uniform[1] < Q(1, 50),
            "Explicit universal majorants exceed the uniform tail budgets")
    logs = log_grid()
    a, _, q, control_integral = certify(CONTROL, logs)
    control_central = central_value_bounds(a, q)
    show("11a1 L(1)", control_central, 12)
    band = (Q("0.2538418608"), Q("0.2538418609"))
    require(band[0] < control_central[0] <= Q("0.25384186085591")
            <= control_central[1] < band[1], "Rank-zero control misses its reference")
    completed_control = tuple(2*endpoint for endpoint in control_integral)
    show("11a1 completed second derivative", completed_control, 12)
    # Reconstructed from the Cycle 3 control and its completion correction.
    completed_reference = (Q("0.03419187944"), Q("0.03419188070"))
    require(0 < completed_control[0] <= completed_reference[0]
            <= completed_reference[1] <= completed_control[1],
            "Completed rank-zero control misses the Cycle 3 reference")

    a, rate, _, integral = certify(TARGET, logs)
    require(a[:11] == [1, -2, -2, 2, -3, 4, -5, 0, 1, 6, -4],
            "389.a1 Fourier coefficient control failed")
    require(integral[0] > 0, "Target integral lower bound is not positive")
    # Cycle 9 supplies the two exact central zeros and the positive sign.
    derivative = 2*rate[0]*integral[0], 2*rate[1]*integral[1]
    show("389.a1 L''(1)", derivative, 12)
    claim = Q(2) if args.broken_bound else Q(7, 5)
    require(claim <= derivative[0] and derivative[1] < Q(8, 5),
            f"Rejected derivative certificate: claimed lower endpoint is {claim}")
    print(f"Accepted rational certificate: L''(1) is between {claim} and 8/5.")


if __name__ == "__main__":
    main()
