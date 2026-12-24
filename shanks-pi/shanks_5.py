"""What is known about the wrong digits in William Shanks's arctan(1/5), checked.

Series: arctan(1/5) = sum (-1)^k / (m * 5^m), m = 2k+1.
Digits: page 319 of Shanks's 1873 paper (Proceedings of the Royal Society 21) and page 86 of his 1853 book.
Erwin Engert's transcription (engert.us) was the first source used here.
The one misprint before place 530 (place 75, 7 for 8) is replaced by the true digit.
"""
from fractions import Fraction as F

A1873 = """
19739 55598 49880 75837 00497 65194 79029 34475 85103 78785 21015 17688
94024 10339 69977 24378 57326 97828 03728 80441 12628 11807 36913 60104
45647 98867 94239 35574 75654 95216 30327 00522 10747 00156 45015 56006
12861 85526 63325 73186 92806 64389 68061 89528 40582 59311 24251 61329
73139 93397 11323 35378 21796 08417 66483 10525 47303 96657 25650 48887
81553 09384 29057 93116 95934 19285 18063 64919 69751 94017 08560 94952
73686 73738 50840 08123 67856 15800 93298 22514 02324 66755 49211 02670
45743 78815 47483 90799 78985 02007 52236 96837 96139 22783 54193 25572
23284 13846 47744 13529 09705 46512 24383 02697 56051 83776 17781 64242
33783 03370 18192 64880 28277 68611 91509 85606 75901 21359 85563 63034
32100 56649 97826 76360 88711 52327 56610 84900 93773 38023 19504 70687
65729 38513 59243 19759 37947 36057 50636 20935 07853 2833
"""
END1853 = "47839296"  # places 602 to 609 in 1853; everything between 530 and 601 is the same
A = "".join(A1873.split())
W = 800
unit = lambda k: 10 ** (W - k)


def arctan_inv(n):
    p, total, sign, m = 10**W // n, 0, 1, 1
    while p:
        total += sign * (p // m)
        p, sign, m = p // n**2, -sign, m + 2
    return total


def cut(x, k):
    """Error made by dropping everything after place k of the fraction x."""
    s = x * 10**k
    return -(s - s.numerator // s.denominator) / 10**k


def skip(x, k, n):
    """Error made by leaving out the n digits after place k and closing the gap."""
    tail = -cut(x, k) * 10**k
    moved = tail * 10**n
    return (moved - moved.numerator // moved.denominator - tail) / 10**k


sci = lambda v, k: f"{float(v * 10**k):+.10f}e-{k}"

if __name__ == "__main__":
    true = arctan_inv(5)
    digits = str(true).zfill(W)
    assert len(A) == 709
    print("places before 530 that differ from the truth (misprint):",
          [i + 1 for i in range(529) if A[i] != digits[i]])
    shanks = digits[:529] + A[529:]
    err = F(int(shanks) - int(digits[:709]), 10**709)

    zero = skip(F(1, 497 * 5**497), 530, 1)
    ferguson = cut(F(1, 29 * 5**29), 568)
    hayes = skip(F(1, 145 * 5**145), 568, 5)
    print("Ferguson's cut term and Hayes's five skipped digits give the same error:", ferguson == hayes)
    left = err - zero
    print("left after the skipped zero:            ", sci(left, 533))
    left -= F(1, 10**533)
    left -= ferguson
    print("left after the unit at 533 and the cut: ", sci(left, 602), " (Smith and Wrench, 1947: 5.2193762669e-602)")
    old = F(int(shanks[:601] + END1853) - int(digits[:609]), 10**609) - zero - F(1, 10**533) - ferguson
    print("the same for the 1853 value:            ", sci(old, 602))
