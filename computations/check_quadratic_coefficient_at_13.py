"""Check the first failure of the one-digit cyclotomic test on 433.a1."""

from argparse import ArgumentParser
from functools import partial
from math import isqrt

from mpmath import iv

from compute_cyclotomic_11 import fourier_coefficients, symbol_evaluator, truncation
from computations.compute_433a1_at_11 import (
    CONDUCTOR, PREFIX, SYMBOL_SCALE, check_manin_rows, real_period, require, trace_433,
)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--assume-unit-at-13", action="store_true",
                        help="submit the false claim that the quadratic coefficient is a 13-adic unit")
    args = parser.parse_args()
    try:
        iv.dps = 45
        symbol = symbol_evaluator(False, conductor=CONDUCTOR, period=real_period(),
                                  coefficient_function=partial(fourier_coefficients, conductor=CONDUCTOR,
                                                               trace_function=trace_433),
                                  prefix=PREFIX, symbol_scale=SYMBOL_SCALE,
                                  relation_check=check_manin_rows)
        trace11, trace13 = trace_433(11), trace_433(13)
        require((trace11, trace13) == (-4, -5), "Point counts at 11 and 13 differ")
        at11 = truncation(symbol, 2, SYMBOL_SCALE, prime=11, trace=trace11, degree=4)
        at13 = truncation(symbol, 2, SYMBOL_SCALE, prime=13, trace=trace13, degree=4)
        at13_deeper = truncation(symbol, 3, SYMBOL_SCALE, prime=13, trace=trace13, degree=4)
        print(f"11: trace {trace11}, coefficients through degree four modulo 11: {at11}")
        print(f"13: trace {trace13}, coefficients through degree four modulo 13: {at13}")
        print(f"13: coefficients through degree four modulo 169: {at13_deeper}")
        require(tuple(value % 13 for value in at13_deeper) == at13,
                "The 13-adic truncations are incompatible")
        require(at11[:3] == (0, 0, 6), "The control at 11 did not recover the unit coefficient")
        if args.assume_unit_at_13:
            require(at13[2] != 0, "The quadratic coefficient at 13 is not a unit")
        require(at13[:4] == (0, 0, 0, 0) and at13[4] != 0,
                "The first nonzero coefficient modulo 13 was not in degree four")
        require(at13_deeper[:3] == (0, 0, 39),
                "The replay does not reproduce the quadratic coefficient 39 modulo 169")

        primes = [p for p in range(13, 90) if all(p % d for d in range(2, isqrt(p)+1))]
        first_zero_trace = next((p for p in primes if trace_433(p) == 0), None)
        require(first_zero_trace == 89, "The first supersingular prime after 11 was not 89")
        print("First failure of good ordinary reduction after 11: p=89, trace 0, 90 points")
    except ValueError as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
