"""
LeetCode 1201: Ugly Number III (Medium)
Approach 1: Binary Search on the Count (Inclusion-Exclusion + bisect_left)
Requires Python 3.10+ (for bisect_left's `key` parameter).
"""

from bisect import bisect_left
from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Precompute pairwise and triple LCMs once before binary search
        ab, ac, bc, abc = lcm(a, b), lcm(a, c), lcm(b, c), lcm(a, b, c)

        def count(x: int) -> int:
            """Count ugly numbers in [1, x] via Inclusion-Exclusion."""
            return (
                x // a
                + x // b
                + x // c
                - x // ab
                - x // bc
                - x // ac
                + x // abc
            )

        # range(M) is a lazy O(1)-memory sequence [0, 1, ..., M - 1].
        # bisect_left finds the smallest x with count(x) >= n (returning M if all < n).
        return bisect_left(range(n * min(a, b, c)), n, key=count)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        # (n, a, b, c, expected)
        (3, 2, 3, 5, 4),
        (4, 2, 3, 4, 6),
        (5, 2, 11, 13, 10),
        (1000000000, 2, 217983653, 336916467, 1999999984),
        (1, 1, 1, 1, 1),
        (7, 7, 7, 7, 49),
    ]

    for idx, (n, a, b, c, expected) in enumerate(test_cases, start=1):
        actual = sol.nthUglyNumber(n, a, b, c)
        assert actual == expected, (
            f"Test {idx} failed for (n={n}, a={a}, b={b}, c={c}): "
            f"expected {expected}, got {actual}"
        )
        print(f"Test {idx} passed: nthUglyNumber({n}, {a}, {b}, {c}) == {actual}")

    print("All tests passed!")
