"""Check the exact permutation acting after Dicke compression."""
from fractions import Fraction
from math import comb

def perm(x, b, swap):
    # Bits in order from most significant to least significant.
    y = x ^ (x >> 1)
    a = 1 << ((b+1)//2 - 1)
    if swap and (y & ~a).bit_count() % 2 == 0:
        y ^= a
    return y

def energy(b, swap):
    return sum(Fraction(comb(b, j), 2**b) * perm(2**j-1, b, swap).bit_count()
               for j in range(b+1))

for width in range(1, 11):
    assert len({perm(x, width, True) for x in range(2**width)}) == 2**width
    assert energy(width, True) == 1 - Fraction(comb(width, width//2), 2**width)
assert energy(2, False) == Fraction(3, 4)
print("Two spins, corrected and raw", energy(2, True), energy(2, False))
