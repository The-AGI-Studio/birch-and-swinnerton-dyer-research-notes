"""Replay Cycle 11 and check the transfer from the finite mesh to the derivative."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from pathlib import Path
from subprocess import run
import sys

from certify_derivative_389 import (
    SCALE, TARGET, coefficients, log_grid, q_bounds, rate_bounds,
    require, show, tail_bounds, weighted_integral,
)


BUDGET_SCALE = 10**15
RATE = (Q(318570140966729, BUDGET_SCALE), Q(318570140966746, BUDGET_SCALE))
FINITE = (Q(151387912534730, 64000000000000), Q(153695805100515, 64000000000000))
BUDGETS = {"fourier": Q(4346674220, BUDGET_SCALE), "time": Q(3767098495066, BUDGET_SCALE)}
DISPLAY = (Q("1.504711705263"), Q("1.532493386416"))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--drop", choices=tuple(BUDGETS),
                        help="set one of the declared tail allowances to zero")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    prior = run([sys.executable, "-B", "certify_derivative_389.py"], cwd=root,
                capture_output=True, text=True, timeout=30)
    require(prior.returncode == 0, f"Cycle 11 replay failed:\n{prior.stdout}{prior.stderr}")
    expected = ("11a1 L(1): [0.253841860855, 0.253841860858]",
                "389.a1 L''(1): [1.504711705263, 1.532493386416]")
    require(all(line in prior.stdout.splitlines() for line in expected),
            "Cycle 11 replay no longer matches its published target and control")
    for line in expected:
        print("Cycle 11 replay:", line)

    inner_rate = rate_bounds(TARGET[0])
    require(0 < RATE[0] <= inner_rate[0] <= inner_rate[1] <= RATE[1], "Rate transfer failed")
    q_upper = Q(q_bounds(RATE, 1)[1], SCALE)
    require(q_upper == Q(727188070493, SCALE) and q_upper < 1,
            "Exponential upper endpoint differs from Cycle 20")
    coeff = coefficients(TARGET)
    finite = weighted_integral(coeff, inner_rate, log_grid())
    require(finite == FINITE, "Finite integral differs from the Cycle 23 mesh")

    majorants = dict(zip(BUDGETS, tail_bounds(RATE[0], q_upper)))
    allowances = dict(BUDGETS)
    if args.drop:
        allowances[args.drop] = Q(0)
    for name, allowance in allowances.items():
        require(0 < majorants[name] <= allowance,
                f"Rejected {name} tail: allowance is below the recomputed majorant")
        require(allowance - majorants[name] < Q(1, BUDGET_SCALE),
                f"{name} allowance is wider than one budget grid unit from the majorant")
        print(f"{name.capitalize()} allowance: {allowance * BUDGET_SCALE} / {BUDGET_SCALE}")
    allowance = sum(allowances.values())
    infinite = finite[0] - allowance, finite[1] + allowance
    require(infinite[0] > 0, "Lower bound for the infinite integral is not positive")
    derivative = 2*RATE[0]*infinite[0], 2*RATE[1]*infinite[1]
    require(DISPLAY[0] <= derivative[0] <= derivative[1] <= DISPLAY[1],
            "Tail-inclusive result does not fit the published displayed interval")
    show("Finite integral", finite, 12)
    show("Infinite integral", infinite, 15)
    show("389.a1 L''(1) with both tails", derivative, 12)


if __name__ == "__main__":
    main()
