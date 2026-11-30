"""Compare the two independently replayed 11-adic calculations."""

from argparse import ArgumentParser
from pathlib import Path
import os
import re
import subprocess
import sys

from compute_cyclotomic_11 import ordinary_root


ROOT = Path(__file__).resolve().parents[1]
MODULUS = 11**3


def measurements(command, coefficient_pattern, regulator_pattern):
    result = subprocess.run([sys.executable, "-B", *command], cwd=ROOT,
                            check=True, capture_output=True, text=True,
                            encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    values = []
    for pattern in (coefficient_pattern, regulator_pattern):
        matches = re.findall(pattern, result.stdout, re.MULTILINE)
        if len(matches) != 1:
            raise SystemExit(f"Expected exactly one measurement matching {pattern}")
        values.append(int(matches[0]))
    return tuple(values)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--swap-regulators", action="store_true",
                        help="assign each curve the other curve's normalized determinant")
    args = parser.parse_args()
    coefficient_pattern = r"^mod 1331: coefficients \(1,T,T\^2\) = \(0, 0, (\d+)\)$"
    c389, r389 = measurements(
        ["compute_cyclotomic_11.py"], coefficient_pattern,
        r"^mod 1331: Euler=918, regulator=(\d+), product=\d+, ratio=\d+$",
    )
    # The 389 coefficient program imports its regulator. Replicate its normalization
    # separately from rational points before using that regulator in the comparison.
    _, from_points = measurements(
        ["compute_regulator_11.py"], r"^Mazur–Stein–Tate regulator = (\d+) mod 1331$",
        r"^generator 12 regulator = (\d+) mod 1331$",
    )
    if from_points != r389:
        raise SystemExit("389.a1: the two regulator replays disagree")
    c433, r433 = measurements(
        ["-m", "computations.compute_433a1_at_11"], coefficient_pattern,
        r"^Generator 12 regulator = (\d+) mod 1331$",
    )
    if args.swap_regulators:
        r389, r433 = r433, r389

    alpha = ordinary_root(MODULUS)
    euler = (1 - pow(alpha, -1, MODULUS))**2 % MODULUS
    print(f"Shared multiplier from a_11=-4: {euler} modulo {MODULUS}")
    for label, coefficient, regulator in (("389.a1", c389, r389), ("433.a1", c433, r433)):
        product = euler*regulator % MODULUS
        if product != coefficient:
            raise SystemExit(f"{label}: coefficient {coefficient} differs from Euler times regulator {product}")
        print(f"{label}: coefficient {coefficient}, regulator {regulator}, quotient 1 modulo {MODULUS}")


if __name__ == "__main__":
    main()
