"""Replay the elementary local checks used to apply published results to 389.a1."""

import sys


def trace_at_good_prime(p):
    # Count the discriminant roots of the quadratic in y at each x, then add O.
    squares = {y * y % p for y in range(1, p)}
    discriminants = [(1 + 4 * (x**3 + x**2 - 2*x)) % p for x in range(p)]
    affine = sum(1 if d == 0 else 2 * (d in squares) for d in discriminants)
    return p - affine


def ordinary_trace(p):
    if 389 % p == 0:
        raise ValueError(f"{p} divides the discriminant: this is not good reduction")
    trace = trace_at_good_prime(p)
    if trace % p == 0:
        raise ValueError(f"{p} is supersingular: trace {trace} is divisible by {p}")
    return trace


def main():
    # Only fixed primes are admitted. The flag runs the matched negative control.
    p = 107 if sys.argv[1:] == ["--supersingular-control"] else 11
    if sys.argv[1:] not in ([], ["--supersingular-control"]):
        raise SystemExit("usage: python check_selmer_11.py [--supersingular-control]")
    trace = ordinary_trace(p)
    if p != 11 or trace != -4:
        raise ValueError("unexpected prime or Frobenius trace")
    print(f"p={p}: good ordinary, a_p={trace}, #E(F_p)={p + 1 - trace}")
    # At q=2, count directly since the discriminant method assumes odd q.
    affine_at_2 = sum((y*y + y - x**3 - x*x + 2*x) % 2 == 0
                      for x in range(2) for y in range(2))
    trace_at_2 = 2 - affine_at_2
    frobenius_disc = (trace_at_2**2 - 4*2) % p
    if trace_at_2 != -2 or pow(frobenius_disc, (p-1)//2, p) != p-1:
        raise ValueError("Frobenius at 2 did not witness residual irreducibility")
    print(f"q=2: a_q={trace_at_2}, discriminant {frobenius_disc} is nonsquare mod {p}")
    # These arithmetic checks complement the cited Galois-image and Selmer results.
    print("The published 389.a1 image record, not this script, supplies 11-adic surjectivity.")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        raise SystemExit(str(error)) from None
