"""Replay the rational exponential input bounds for the 65/64 to 66/64 cell."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from math import factorial, isqrt


S = 10**12
PI_SCALE = 10**16
RATE_SCALE = 10**15


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def grid(lower, upper, scale=S, inward=False):
    scaled_upper = upper * scale
    return (lower * scale).__floor__(), (
        scaled_upper.__floor__() if inward else scaled_upper.__ceil__()
    )


def arctan_reciprocal(n):
    lower = sum(Q((-1)**k, (2*k + 1) * n**(2*k + 1)) for k in range(16))
    return lower, lower + Q(1, 33*n**33)


def exp_polynomials(x):
    require(0 <= x < 1, "Exponential argument outside the checked range")
    degree20 = sum((-x)**k / factorial(k) for k in range(21))
    next_term = x**21 / factorial(21)
    return degree20 - next_term, degree20


def positive_grid_product(first, second):
    require(0 <= first[0] <= first[1] and 0 <= second[0] <= second[1],
            "Input is not a nonnegative interval")
    return first[0]*second[0] // S, -(-first[1]*second[1] // S)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--inward", action="store_true",
                        help="plant a defect by flooring the upper exponential endpoint at t=1")
    args = parser.parse_args()

    at5 = arctan_reciprocal(5)
    at239 = arctan_reciprocal(239)
    pi = grid(16*at5[0] - 4*at239[1], 16*at5[1] - 4*at239[0], PI_SCALE)
    require(pi == (31415926535897932, 31415926535897933), "Pi grid interval differs")
    radicand = 389*S*S
    root = isqrt(radicand)
    require(root == 19723082923316 and root*root < radicand < (root + 1)**2,
            "Square-root bracket differs")
    rate = grid(Q(2*pi[0]*S, PI_SCALE*(root + 1)),
                Q(2*pi[1]*S, PI_SCALE*root), RATE_SCALE)
    require(rate == (318570140966729, 318570140966746), "Rate grid interval differs")

    x = Q(1, 4)
    positive_sum = sum(x**k / factorial(k) for k in range(21))
    positive_tail = x**21 / factorial(21) / (1 - x/22)
    control = grid(*exp_polynomials(x))
    require(control == grid(1 / (positive_sum + positive_tail), 1 / positive_sum)
            == (778800783071, 778800783072), "Independent reciprocal control differs")
    require(grid(*exp_polynomials(Q(0))) == (S, S), "Zero-input control differs")

    rate_lo, rate_hi = (Q(n, RATE_SCALE) for n in rate)
    require(0 < rate_lo <= rate_hi < Q(1, 3), "Rate exceeds the stated remainder range")
    q_one_lower = exp_polynomials(rate_hi)[0]
    q_one_upper = exp_polynomials(rate_lo)[1]
    q_one = grid(q_one_lower, q_one_upper, inward=args.inward)
    q_step = grid(exp_polynomials(rate_hi / 64)[0], exp_polynomials(rate_lo / 64)[1])
    print(f"Pi interval: {pi} / {PI_SCALE}")
    print(f"Square root interval: ({root}, {root + 1}) / {S}")
    print(f"Rate interval: {rate} / {RATE_SCALE}")
    print(f"Reciprocal control: {control} / {S}; zero-input control: 1")
    print(f"Exponential at 1: {q_one} / {S}; step multiplier: {q_step} / {S}")

    require(not args.inward or Q(q_one[1], S) < q_one_lower,
            "Planted upper endpoint did not fall below the lower Taylor bound")
    require(Q(q_one[1], S) >= q_one_lower,
            "Upper endpoint at 1 lies below even the lower Taylor bound")
    require(q_one == (727188070492, 727188070493) and q_step == (995034709559, 995034709560),
            "Starting exponential intervals differ from the cell replay")

    q_left = positive_grid_product(q_one, q_step)
    q_right = positive_grid_product(q_left, q_step)
    require(q_left == (723577370516, 723577370519)
            and q_right == (719984598714, 719984598719), "Cell endpoint updates differ")
    print(f"Exponential at 65/64: {q_left} / {S}; at 66/64: {q_right} / {S}")
    print(f"Cell input band: ({q_right[0]}, {q_left[1]}) / {S}")


if __name__ == "__main__":
    main()
