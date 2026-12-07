"""
LeetCode 2086: Minimum Number of Food Buckets to Feed the Hamsters (Medium)
Approaches:
1. Solution: Greedy Right-Feed / Future-Feed (O(n) time, O(1) space)
2. SolutionMath: Impossibility Check + Non-Overlapping "H.H" Counting (O(n) time, O(1) space)
"""


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0
        while i < n:
            if hamsters[i] != "H":
                i += 1
                continue
            # Prefer placing a bucket at i + 1 ("right-feed" / "future-feed"):
            # it feeds i AND also feeds i + 2 if hamsters[i + 2] == 'H'.
            if i + 1 < n and hamsters[i + 1] == ".":
                buckets += 1
                i += 2  # Combined with i += 1 below, jumps to i + 3
            elif i > 0 and hamsters[i - 1] == ".":
                # Right side is blocked; fall back to placing a bucket at i - 1.
                buckets += 1
            else:
                return -1
            i += 1
        return buckets


class SolutionMath:
    def minimumBuckets(self, hamsters: str) -> int:
        # A hamster is unfed iff both sides are blocked (out of bounds or 'H').
        # Otherwise, each non-overlapping "H.H" shares one bucket, saving 1 from count("H").
        return (
            -1
            if "HHH" in hamsters
            or hamsters.endswith("HH")
            or hamsters.startswith("HH")
            or hamsters == "H"
            else hamsters.count("H") - hamsters.count("H.H")
        )


def _brute_force_dp(hamsters: str) -> int:
    """Reference exact DP solver (O(n) states, exhaustive over bucket/no-bucket choices)."""
    n = len(hamsters)
    INF = 10**9
    # State: (index, prev_has_bucket, need_bucket_at_current)
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def dp(i: int, prev_bucket: bool, must_place_here: bool) -> int:
        if i == n:
            return INF if must_place_here else 0
        if hamsters[i] == "H":
            if must_place_here:
                return INF  # Cannot place a bucket on a hamster
            if prev_bucket:
                # Already fed by bucket at i - 1
                return dp(i + 1, False, False)
            # Must be fed by a bucket at i + 1
            return dp(i + 1, False, True)
        # hamsters[i] == '.'
        place = 1 + dp(i + 1, True, False)
        if must_place_here:
            return place
        skip = dp(i + 1, False, False)
        return min(place, skip)

    ans = dp(0, False, False)
    return -1 if ans >= INF else ans


if __name__ == "__main__":
    import random

    greedy_sol = Solution()
    math_sol = SolutionMath()

    test_cases = [
        # (hamsters, expected)
        ("H..H", 2),          # Example 1: two separate buckets needed
        (".H.H.", 1),         # Example 2: one shared bucket at index 2
        (".HHH.", -1),        # Example 3: middle hamster trapped ("HHH")
        ("H", -1),            # Single hamster, no empty spot
        (".", 0),             # No hamsters
        ("...", 0),           # All empty
        ("HH", -1),           # Both trapped (startswith & endswith "HH")
        ("HH.", -1),          # Left edge trapped (startswith "HH")
        (".HH", -1),          # Right edge trapped (endswith "HH")
        (".HH.", 2),          # Each hamster needs its own outer bucket
        ("H.H.H", 2),         # Non-overlapping "H.H" chain: 3 - 1 = 2
        ("H.H.H.H", 2),       # Two disjoint "H.H" pairs: 4 - 2 = 2
        (".HH.HH.", 3),       # Outer buckets + one shared middle bucket: 4 - 1 = 3
        ("H.HH.H", 2),        # Wait: index 1 feeds 0 & 2; index 4 feeds 3 & 5 -> 2!
        ("H." * 50000, 25000),  # Stress test: n = 100,000 alternating H.H.H...
    ]

    for idx, (hamsters, expected) in enumerate(test_cases, start=1):
        actual_greedy = greedy_sol.minimumBuckets(hamsters)
        actual_math = math_sol.minimumBuckets(hamsters)
        assert actual_greedy == expected, (
            f"Test {idx} (Greedy) failed for {hamsters!r}: expected {expected}, got {actual_greedy}"
        )
        assert actual_math == expected, (
            f"Test {idx} (Math) failed for {hamsters!r}: expected {expected}, got {actual_math}"
        )
        preview = repr(hamsters) if len(hamsters) <= 16 else f"<str len={len(hamsters)}>"
        print(f"Test {idx} passed: minimumBuckets({preview}) == {actual_greedy}")

    # Exhaustive verification on all strings up to length 10 (2^1 + ... + 2^10 = 2046 strings)
    for length in range(1, 11):
        for mask in range(1 << length):
            s = "".join("H" if (mask >> bit) & 1 else "." for bit in range(length))
            ref = _brute_force_dp(s)
            assert greedy_sol.minimumBuckets(s) == ref, f"Greedy mismatch on {s!r}"
            assert math_sol.minimumBuckets(s) == ref, f"Math mismatch on {s!r}"

    # Randomized differential testing on longer strings
    rng = random.Random(2086)
    for _ in range(300):
        length = rng.randint(1, 50)
        s = "".join(rng.choice("H.") for _ in range(length))
        ref = _brute_force_dp(s)
        assert greedy_sol.minimumBuckets(s) == ref, f"Greedy mismatch on {s!r}"
        assert math_sol.minimumBuckets(s) == ref, f"Math mismatch on {s!r}"

    print("All 2,046 exhaustive tests (len <= 10) + 300 random tests passed!")
    print("All tests passed!")
