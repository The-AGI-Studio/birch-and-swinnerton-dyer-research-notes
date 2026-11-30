"""Exact Manin-symbol reduction at prime levels 389 and 11."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from math import lcm


# y^2 + y = x^3 + a2*x^2 + a4*x + a6.
CURVES = {389: (1, -2, 0), 11: (-1, -10, -20)}
TWO = ((2, 0, 0, 1), (1, 0, 0, 2), (2, 1, 0, 1), (1, 0, 1, 2))


def trace_of_frobenius(prime, curve):
    a2, a4, a6 = curve
    affine = sum(
        (y*y + y - (x**3 + a2*x*x + a4*x + a6)) % prime == 0
        for x in range(prime) for y in range(prime)
    )
    return prime - affine


def index(c, d, level):
    """Index for the line (1,d/c) or (0,1)."""
    c %= level
    d %= level
    if c:
        return d * pow(c, -1, level) % level
    if not d:
        raise ValueError("zero projective representative")
    return level


def terms(pairs):
    row = {}
    for col, value in pairs:
        row[col] = row.get(col, 0) + value
    return {col: Q(val) for col, val in row.items() if val}


def relations(level, a2):
    """Rows for S, order three, real conjugation and T_2 - a_2."""
    for family in range(4):
        for k in range(level + 1):
            c, d = (1, k) if k < level else (0, 1)
            if family == 0:
                entries = [(k, 1), (index(d, -c, level), 1)]
            elif family == 1:
                entries = [(k, 1), (index(d, -c-d, level), 1),
                           (index(-c-d, c, level), 1)]
            elif family == 2:
                entries = [(k, 1), (index(-c, d, level), -1)]
            else:
                entries = [(index(c*r+d*t, c*s+d*u, level), 1)
                           for r, s, t, u in TWO]
                entries.append((k, -a2))
            yield terms(entries)


def add_scaled(dest, row, multiplier):
    for k, val in row.items():
        updated = dest.get(k, 0) + multiplier * val
        if updated:
            dest[k] = updated
        else:
            dest.pop(k, None)


def reduce_row(row, derivation, pivots):
    for k in sorted(pivots):
        if k in row:
            rule, proof = pivots[k]
            multiplier = -row[k]
            add_scaled(row, rule, multiplier)
            add_scaled(derivation, proof, multiplier)


def reduce_symbol(rows, symbol):
    pivots = {}
    for index, original in enumerate(rows):
        row, proof = dict(original), {index: Q(1)}
        reduce_row(row, proof, pivots)
        if row:
            column = min(row)
            coefficient = row[column]
            pivots[column] = ({k: v/coefficient for k, v in row.items()},
                              {k: v/coefficient for k, v in proof.items()})
    residual, proof = {symbol: Q(1)}, {}
    reduce_row(residual, proof, pivots)
    # The original symbol equals its residual plus this combination of input rows.
    proof = {k: -v for k, v in proof.items()}
    return pivots, residual, proof


def run(level, planted):
    trace = trace_of_frobenius(2, CURVES[level])
    rows = list(relations(level, trace))
    pivots, remainder, proof = reduce_symbol(rows, level)
    if planted and level == 389:
        first = min(proof)
        proof[first] += 1
    recomposed = dict(remainder)
    for k, amount in proof.items():
        add_scaled(recomposed, rows[k], amount)
    if recomposed != {level: Q(1)}:
        raise SystemExit(f"REJECT: recomposed level-{level} certificate is not the central symbol")
    dimension = level + 1 - len(pivots)
    scale = lcm(*(value.denominator for value in proof.values()))
    integer_terms = [(k, int(scale * value)) for k, value in sorted(proof.items())]
    if level == 11 and not planted:
        # In the one-dimensional control quotient the central symbol is the free generator.
        functional = {level: Q(1)}
        for k in sorted(pivots, reverse=True):
            row, _ = pivots[k]
            functional[k] = -sum(value * functional[j] for j, value in row.items() if j != k)
        if any(sum(value * functional[j] for j, value in row.items()) for row in rows):
            raise SystemExit("REJECT: level-11 functional fails a relation")
        print("level 11 normalized functional: [" + ", ".join(str(functional[k]) for k in range(level + 1)) + "]")
    print(f"level {level}: a_2={trace}, symbols={level + 1}, rank={len(pivots)}, "
          f"dimension={dimension}, residual={remainder}, certificate rows={len(proof)}, "
          f"integer scale={scale}")
    return dimension, remainder, scale, integer_terms


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--wrong-certificate", action="store_true",
                        help="add one to a coefficient in the target certificate")
    parser.add_argument("--show-certificate", action="store_true",
                        help="print the target's exact row multipliers")
    args = parser.parse_args()
    target = run(389, args.wrong_certificate)
    control = run(11, False)
    if target[0] != 1 or target[1] or control[0] != 1 or control[1] != {11: Q(1)}:
        raise SystemExit("REJECT: target or control residue differs from the stated result")
    if args.show_certificate:
        print("target integer certificate:", target[3])


if __name__ == "__main__":
    main()
