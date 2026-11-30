"""Enclose L''(E,1) for two fixed elliptic curves of root number +1."""

from math import isqrt
import sys

from mpmath import iv


CUTOFF = 128
PANELS = ((1, 4, 256), (4, 8, 128), (8, 16, 64), (16, 32, 32),
          (32, 64, 16), (64, 128, 8))
TARGET = (389, 1, -2, 0)  # N and the coefficients of x^2, x and 1.
CONTROL = (11, -1, -10, -20)


def coefficients(curve):
    conductor, b, c, d = curve
    a = [0] + [1] * CUTOFF
    for p in range(2, CUTOFF + 1):
        if any(p % divisor == 0 for divisor in range(2, isqrt(p) + 1)):
            continue
        # At the two semistable models, this counts the points on the reduction,
        # including the node when p divides N. The point at infinity cancels in a_p.
        affine = sum((y*y + y - (x**3 + b*x*x + c*x + d)) % p == 0
                     for x in range(p) for y in range(p))
        ap = p - affine
        euler_term = 0 if conductor % p == 0 else p
        power, previous, current = p, 1, ap
        while power <= CUTOFF:
            for n in range(power, CUTOFF + 1, power):
                if n % (power*p):
                    a[n] *= current
            power *= p
            previous, current = current, ap*current - euler_term*previous
    return a[1:]


def symmetric_error(bound):
    return iv.mpf([-bound.b, bound.b])


def central_value(a, rate, reflection):
    q = iv.exp(-rate)
    finite = reflection * sum(value * q**n / n for n, value in enumerate(a, 1))
    # |a_n| <= 2n, including at bad primes, bounds the missing geometric tail.
    tail = 2 * reflection * q**(len(a) + 1) / (1 - q)
    return finite + symmetric_error(tail)


def weighted_panel(a, rate, start, end, denominator):
    h = iv.mpf(1) / denominator
    count = (end - start) * denominator
    total = iv.mpf(0)
    q, step = iv.exp(-rate*start), iv.exp(-rate*h)
    for j in range(count + 1):
        t = start + j*h
        series = iv.mpf(0)
        for value in reversed(a):
            series = (series + value) * q
        weight = 1 if j in (0, count) else (4 if j % 2 else 2)
        total += weight * iv.log(t)**2 * series
        q *= step

    # Bounds for (log^2(t))^(j) on [1,128], for j = 0,...,4.
    # Sum the exponential bound at the left endpoints of the Simpson pairs.
    fourth_derivative_bound = iv.mpf(0)
    for n, value in enumerate(a, 1):
        if value:
            k = n * rate
            polynomial = 25*k**4 + 40*k**3 + 72*k*k + 104*k + 82
            fourth_derivative_bound += (abs(value) * polynomial * iv.exp(-k*start)
                                        / (1 - iv.exp(-2*k*h)))
    return h * total / 3, h**5 * fourth_derivative_bound / 90


def weighted_tail(rate, start, cutoff):
    # Bound 2*sum |a_n| integral_start^infty t^2 exp(-rate*n*t) dt, n > cutoff.
    q = iv.exp(-rate * start)
    k = rate * (cutoff + 1)
    return (4 / rate * (start**2 + 2*start/k + 2/k**2)
            * q**(cutoff + 1) / (1 - q))


def second_derivative(a, rate, l1):
    integral, quadrature_error, coefficient_tail = (iv.mpf(0) for _ in range(3))
    for start, end, denominator in PANELS:
        # The exponential decays faster later in the integral. Use fewer terms
        # there and include all omitted terms in each panel's analytic bound.
        cutoff = min(len(a), (CUTOFF + start - 1) // start)
        estimate, error = weighted_panel(a[:cutoff], rate, start, end, denominator)
        integral += estimate
        quadrature_error += error
        coefficient_tail += weighted_tail(rate, start, cutoff)
    time_tail = weighted_tail(rate, PANELS[-1][1], 0)
    completed_error = 2*quadrature_error + coefficient_tail + time_tail
    completed_second = 2*integral + symmetric_error(completed_error)
    log_gamma_derivative = -iv.log(rate) - iv.euler
    result = rate*completed_second + (log_gamma_derivative**2 - iv.pi**2/6)*l1
    return result, (2*quadrature_error, coefficient_tail, time_tail)


def main():
    if sys.argv[1:] not in ([], ["--omit-reflection"]):
        raise SystemExit("usage: python compute_l_derivative.py [--omit-reflection]")
    iv.dps = 45
    reflection = 1 if sys.argv[1:] else 2
    control_rate = 2*iv.pi / iv.sqrt(CONTROL[0])
    control_a = coefficients(CONTROL)
    control_l1 = central_value(control_a, control_rate, reflection)
    print(f"11a1 L(1) enclosure: {control_l1}", flush=True)
    # The independently tabulated rank-zero value is inside this narrow band.
    if not (control_l1.a >= iv.mpf("0.25384186085") and
            control_l1.b <= iv.mpf("0.25384186086")):
        raise SystemExit("Rank-zero control failed: L(1) misses the LMFDB band")
    control_l2, _ = second_derivative(control_a, control_rate, control_l1)
    print(f"11a1 L''(1) enclosure: {control_l2}", flush=True)

    target_rate = 2*iv.pi / iv.sqrt(TARGET[0])
    target_a = coefficients(TARGET)
    if target_a[:11] != [1, -2, -2, 2, -3, 4, -5, 0, 1, 6, -4]:
        raise SystemExit("389.a1 coefficients miss the published q-expansion")
    target_l1 = central_value(target_a, target_rate, reflection)
    target_l2, errors = second_derivative(target_a, target_rate, target_l1)
    print(f"389.a1 L(1) enclosure: {target_l1}")
    print(f"389.a1 L''(1) enclosure: {target_l2}")
    print(f"389.a1 L''(1)/2 enclosure: {target_l2 / 2}")
    for label, bound in zip(("Simpson", "coefficient tail", "time tail"), errors):
        print(f"389.a1 completed-derivative {label} bound: {bound.b}")
    if not (target_l2.a > 1 and target_l2.delta < iv.mpf("1e-6")):
        raise SystemExit("Target enclosure does not meet its width and sign controls")


if __name__ == "__main__":
    main()
