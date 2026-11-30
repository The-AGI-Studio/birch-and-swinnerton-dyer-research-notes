"""Replay rational checks behind the logarithm remainder, with an optional Lean capability probe."""

from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from certify_derivative_389 import log_unit_bounds


NODES = (Fraction(0), Fraction(1, 129), Fraction(1, 65), Fraction(1, 3))


def check_tail(divisor):
    for z in NODES:
        u = (1 + z) / (1 - z)
        partial, previous_upper = log_unit_bounds(u)
        first = 2*z**21 / 21
        first_two = first + 2*z**23 / 23
        upper = 2*z**21 / (divisor * (1 - z*z))
        if not 0 <= first <= first_two <= upper:
            raise SystemExit(f"Tail allowance at z={z} is below a finite omitted sum")
        if partial + upper != previous_upper:
            raise SystemExit(f"Tail allowance at z={z} differs from Cycle 11")
        print(f"z={z}: first two omitted terms fit; allowance is {float(upper):.12g}")
    comparisons = 0
    for z in NODES:
        for t in NODES:
            if t <= z:
                left, right = 1 - t*t, 1 - z*z
                if not 0 < right <= left:
                    raise SystemExit(f"Denominator comparison failed at t={t}, z={z}")
                comparisons += 1
    print(f"{comparisons} ordered pairs preserve the positive denominator comparison")


def lean_probe(executable):
    probes = (
        ("core", "import Lean\n#check Lean.Rat\n#check Int\n"),
        ("real", "import Lean\n#check Real\n#check Real.log\n#check intervalIntegral\n"),
        ("mathlib_log", "import Mathlib.Analysis.SpecialFunctions.Log.Basic\n#check Real.log\n"),
    )
    with TemporaryDirectory(prefix="bsd-log-probe-") as scratch:
        root = Path(scratch)
        for name, source in probes:
            file = root / f"{name}.lean"
            file.write_text(source, encoding="utf-8")
            result = run([executable, file.name], cwd=root, capture_output=True, text=True, encoding="utf-8")
            print(f"{name}: Lean exit {result.returncode}")
            print((result.stdout + result.stderr).strip())
            if name == "core" and result.returncode:
                raise SystemExit("The Lean core control failed")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--wrong-tail", action="store_true",
                        help="claim the upper allowance can use 23 in place of 21")
    parser.add_argument("--lean", metavar="EXECUTABLE", help="also probe this existing Lean installation")
    args = parser.parse_args()
    check_tail(23 if args.wrong_tail else 21)
    if args.lean:
        lean_probe(args.lean)


if __name__ == "__main__":
    main()
