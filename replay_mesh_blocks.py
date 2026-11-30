"""Replay the finite 389.a1 mesh in blocks and verify the ordered cell coverage."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import groupby

from certify_derivative_389 import (
    END_TIME, PANELS_PER_UNIT, SCALE, TARGET, coefficients, log_grid, multiply,
    q_bounds, rate_bounds, require, series_bounds, show, weighted_integral,
)


FIRST = PANELS_PER_UNIT
STOP = END_TIME * PANELS_PER_UNIT
BLOCK_SIZE = PANELS_PER_UNIT
DENOMINATOR = SCALE * PANELS_PER_UNIT


def mesh_cells(coeff, rate, logs):
    q = q_bounds(rate, 1)
    step = q_bounds(rate, Q(1, PANELS_PER_UNIT))
    for index, (left, right) in enumerate(zip(logs, logs[1:]), FIRST):
        next_q = multiply(q, step)
        log_band = left[0], right[1]
        polynomial = series_bounds(coeff, (next_q[0], q[1]))
        band = multiply(multiply(log_band, log_band), polynomial)
        if index == FIRST + 1:
            require(band == (-860881370, -212464803), "Cycle 22 cell comparison failed")
        q = next_q
        yield index, band


def plant_defect(cells, fault):
    for index, band in cells:
        if fault == "missing-last" and index == STOP - 1:
            continue
        if index == FIRST + 1:
            if fault == "missing":
                continue
            if fault == "duplicate":
                yield index, band
            if fault == "substitute":
                yield index - 1, band
                continue
        yield index, band


def checked_cells(cells, first, stop):
    expected = first
    for index, band in cells:
        require(expected < stop, f"Coverage: unexpected extra cell {index} after {stop - 1}")
        require(index == expected, f"Coverage: expected cell {expected}, got {index}")
        yield index, band
        expected += 1
    require(expected == stop, f"Coverage: stopped at {expected}, expected stop {stop}")


def block_subtotals(cells):
    for block, rows in groupby(cells, key=lambda row: (row[0] - FIRST) // BLOCK_SIZE):
        count = lower = upper = 0
        for _, (lo, hi) in rows:
            require(lo <= hi, "Reversed cell bounds")
            lower += lo
            upper += hi
            count += 1
        yield FIRST + block * BLOCK_SIZE, count, lower, upper


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--fault", choices=("missing", "duplicate", "substitute", "missing-last"),
                        help="plant a missing, duplicated, relabelled or final missing cell")
    args = parser.parse_args()
    sample = [(5, (0, 0)), (6, (0, 0))]
    require(list(checked_cells(sample, 5, 7)) == sample, "Small coverage control differs")

    coeff = coefficients(TARGET)
    rate = rate_bounds(TARGET[0])
    logs = log_grid()
    cells = plant_defect(mesh_cells(coeff, rate, logs), args.fault)
    blocks = list(block_subtotals(checked_cells(cells, FIRST, STOP)))
    require(len(blocks) == END_TIME - 1 and all(count == BLOCK_SIZE for _, count, _, _ in blocks),
            "Mesh blocks are incomplete")
    total = sum(block[2] for block in blocks), sum(block[3] for block in blocks)
    finite = tuple(Q(endpoint, DENOMINATOR) for endpoint in total)
    require(finite == weighted_integral(coeff, rate, logs), "Cycle 11 unblocked subtotal differs")
    for start, count, lo, hi in blocks:
        print(f"Block: {start:4} {count:2} {lo:15} {hi:15}")
    print(f"Coverage: {STOP - FIRST} cells in {len(blocks)} blocks; indices {FIRST} through {STOP - 1}")
    print(f"Total: {total} / {DENOMINATOR}")
    show("Finite integral", finite, 12)


if __name__ == "__main__":
    main()
