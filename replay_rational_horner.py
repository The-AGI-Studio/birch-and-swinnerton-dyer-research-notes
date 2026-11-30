"""Replay the Lean certificates with Lean 4.8.0 and Python's standard library."""

from argparse import ArgumentParser
from os import environ
from pathlib import Path
from subprocess import PIPE, run
from sys import executable
from tempfile import TemporaryDirectory


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--lean", default="lean", help="Lean 4.8.0 executable")
    parser.add_argument("--witness", action="store_true", help="also check the Cycle 18 midpoint")
    parser.add_argument("--cell", action="store_true", help="also check the Cycle 22 cell contribution")
    parser.add_argument("--derivative", action="store_true", help="also check the Cycle 26 derivative arithmetic")
    parser.add_argument("--block", action="store_true", help="also check the Cycle 27 first 64 cells")
    parser.add_argument("--hard-block", action="store_true", help="also check the Cycle 28 next 64 cells")
    parser.add_argument("--generated-block", type=int, metavar="START",
                        help="use a generated table for a 64-cell block starting at START")
    parser.add_argument("--wrong-generated-bound", action="store_true",
                        help="plant a one-unit error in the generated table")
    args = parser.parse_args()
    generated = args.generated_block is not None
    if args.wrong_generated_bound and not generated:
        parser.error("--wrong-generated-bound requires --generated-block")
    check_hard_block = args.hard_block or generated
    check_first_block = args.block or check_hard_block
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
        if args.derivative or check_hard_block:
            modules.append("CheckMeshCoverage")
        if args.derivative:
            modules.append("CheckDerivativeTransfer")
        if check_first_block:
            modules.append("CheckFirstMeshBlock")
        if check_hard_block:
            modules.append("CheckHardMeshBlock")
        if generated:
            command = [executable, "-X", "utf8", "-B", "generate_mesh_block.py", str(args.generated_block)]
            if args.wrong_generated_bound:
                command.append("--wrong-bound")
            table = run(command, cwd=root, stdout=PIPE, encoding="utf-8")
            if table.returncode:
                raise SystemExit(table.returncode)
            (output / "GeneratedMeshInput.lean").write_bytes(table.stdout.encode("utf-8"))
            modules.extend(("GeneratedMeshInput", "CheckGeneratedMeshBlock"))
        for module in modules:
            source_dir = output if module == "GeneratedMeshInput" else root
            result = run([args.lean, "-o", str(output / (module + ".olean")), module + ".lean"],
                         cwd=source_dir, env=env)
            if result.returncode:
                raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
