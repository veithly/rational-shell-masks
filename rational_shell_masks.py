"""Exact integer projection masks for a square-root band and rational cutoff."""
from math import isqrt


def _check(n: int, scale: int, num: int, den: int) -> None:
    if any(type(v) is not int for v in (n, scale, num, den)):
        raise TypeError("bounds and scale must be integers")
    if n < 1 or scale < 1 or num < 0 or den < 1 or 2*num >= den:
        raise ValueError("require n, scale >= 1 and 0 <= num/den < 1/2")


def floor_root(n: int, k: int) -> int:
    """Largest a >= 0 with a**k <= n, using integer comparisons only."""
    if type(n) is not int or type(k) is not int:
        raise TypeError("root inputs must be integers")
    if n < 0 or k < 1:
        raise ValueError("require n >= 0 and k >= 1")
    if n < 2 or k == 1:
        return n
    hi = 1 << ((n.bit_length() + k - 1)//k)
    lo = 0
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    return lo


def real_band_can_activate(n: int, scale: int, num: int, den: int) -> bool:
    """Nonempty real shell above a strict rational cutoff."""
    _check(n, scale, num, den)
    return n**(den-2*num)>scale**(2*den)


def integer_band(n: int, scale: int, num: int, den: int) -> range:
    """All x with sqrt(n)/2 <= scale*x <= sqrt(n) and x > n**(num/den)."""
    _check(n, scale, num, den)
    sqrt_floor = isqrt(n)
    sqrt_ceil = sqrt_floor + (sqrt_floor**2 != n)
    geometric_lo = (sqrt_ceil + 2*scale - 1)//(2*scale)
    cutoff_lo = floor_root(n**num, den)+1
    hi = sqrt_floor//scale
    return range(max(geometric_lo,cutoff_lo), hi+1)
