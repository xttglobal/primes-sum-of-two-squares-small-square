#!/usr/bin/env python3
# Copyright (c) 2026 XTT. Released under Apache 2.0 license as described in the file LICENSE.
"""Minimum positive b with L < a*a + b*b <= U prime and a >= b."""
from math import isqrt


def prime(n):
    if n % 2 == 0:
        return n == 2
    return n > 1 and all(n % d for d in range(3, isqrt(n) + 1, 2))


def witness(lower, upper):
    for b in range(1, isqrt(upper // 2) + 1):
        start = max(b, isqrt(max(0, lower - b*b)) + 1)
        for a in range(start, isqrt(upper - b*b) + 1):
            p = a*a + b*b
            if prime(p):
                return b, a, p
    return None


if __name__ == "__main__":
    print("k b a p")
    for k in range(40):
        result = witness(2**k, min(2**(k+1), 10**12))
        print(k, *(result or ("-", "-", "-")))
