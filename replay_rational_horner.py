"""Replay the Lean certificates with Lean 4.8.0 and Python's standard library."""

from argparse import ArgumentParser
from os import environ
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--lean", default="lean", help="Lean 4.8.0 executable")
    parser.add_argument("--witness", action="store_true", help="also check the Cycle 18 midpoint")
    parser.add_argument("--cell", action="store_true", help="also check the Cycle 22 cell contribution")
    parser.add_argument("--derivative", action="store_true", help="also check the Cycle 26 derivative arithmetic")
    parser.add_argument("--block", action="store_true", help="also check the Cycle 27 first 64 cells")
    parser.add_argument("--hard-block", action="store_true", help="also check the Cycle 28 next 64 cells")
    args = parser.parse_args()
    check_first_block = args.block or args.hard_block
    root = Path(__file__).resolve().parent
    with TemporaryDirectory(prefix="bsd-horner-lean-") as scratch:
        output = Path(scratch)
        env = dict(environ, LEAN_PATH=str(output))
        modules = ["CheckSignedHorner", "ReplayIntegrationCell", "CheckRationalHorner"]
        if args.witness:
            modules.append("CheckHornerCellWitness")
        if args.cell or args.derivative or check_first_block:
            modules.append("CheckExponentialInput")
        if args.cell or check_first_block:
            modules.append("CheckLogarithmCell")
        if args.derivative or args.hard_block:
            modules.append("CheckMeshCoverage")
        if args.derivative:
            modules.append("CheckDerivativeTransfer")
        if check_first_block:
            modules.append("CheckFirstMeshBlock")
        if args.hard_block:
            modules.append("CheckHardMeshBlock")
        for module in modules:
            result = run([args.lean, "-o", str(output / (module + ".olean")), module + ".lean"],
                         cwd=root, env=env)
            if result.returncode:
                raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
