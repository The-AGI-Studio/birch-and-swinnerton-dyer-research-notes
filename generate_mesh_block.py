"""Generate the Lean input table for one 64-cell block of the Cycle 23 mesh."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import islice

from replay_mesh_blocks import (
    BLOCK_SIZE, FIRST, STOP, TARGET, checked_cells, coefficients, log_grid, mesh_cells,
    multiply, q_bounds, rate_bounds, require,
)

CHUNK_SIZE = 8
FIRST_UNCHECKED = 192


def generate(start, wrong_bound=False):
    require(FIRST_UNCHECKED <= start <= STOP - BLOCK_SIZE and start % BLOCK_SIZE == 0,
            f"Use a block start divisible by {BLOCK_SIZE} from {FIRST_UNCHECKED} to {STOP - BLOCK_SIZE}")
    rate = rate_bounds(TARGET[0])
    q = q_bounds(rate, 1)
    step = q_bounds(rate, Fraction(1, FIRST))
    for _ in range(FIRST, start):
        q = multiply(q, step)
    first_q = q

    all_cells = checked_cells(mesh_cells(coefficients(TARGET), rate, log_grid()), FIRST, STOP)
    cells = iter(islice(all_cells, start - FIRST, start + BLOCK_SIZE - FIRST))
    rows = []
    for offset in range(0, BLOCK_SIZE, CHUNK_SIZE):
        lo = hi = 0
        for index in range(start + offset, start + offset + CHUNK_SIZE):
            label, (lower, upper) = next(cells)
            require(label == index, "Unexpected cell label in the generated table")
            lo += lower
            hi += upper
            q = multiply(q, step)
        upper_q = q[1] - 1 if wrong_bound and offset == 0 else q[1]
        rows.append(f"  (({q[0]}, {upper_q}), ({lo}, {hi}))")
    power = (start // FIRST).bit_length() - 1
    base = FIRST * 2**power
    row_text = ",\n".join(rows)
    return f"""import ReplayIntegrationCell

namespace BSDGeneratedMeshInput

def start : Nat := {start}
def base : Nat := {base}
def power : Nat := {power}
def firstQ : BSDIntegrationCell.Band := ({first_q[0]}, {first_q[1]})

-- Each row gives the final exponential band and the eight-cell subtotal.
def table : List (BSDIntegrationCell.Band × BSDIntegrationCell.Band) := [
{row_text}
]

end BSDGeneratedMeshInput
"""


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("start", type=int, help="first left-endpoint index of a 64-cell block")
    parser.add_argument("--wrong-bound", action="store_true",
                        help="decrease the first checkpoint upper bound by one")
    args = parser.parse_args()
    print(generate(args.start, args.wrong_bound), end="")


if __name__ == "__main__":
    main()
