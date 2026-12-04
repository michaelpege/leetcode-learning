"""
LeetCode 2140: Solving Questions With Brainpower (Medium)
Approach: Top-Down Dynamic Programming (Cached Backtracking / Memoization)
"""

import sys


class Solution:
    def mostPoints(self, questions: list[list[int]]) -> int:
        cache = {}

        def backtrack(curQIdx: int) -> int:
            if curQIdx >= len(questions):
                return 0

            if curQIdx in cache:
                return cache[curQIdx]

            # Choose the better of:
            # 1) Solve curQIdx: earn points and jump past the next brainpower questions
            # 2) Skip curQIdx: move directly to curQIdx + 1
            cache[curQIdx] = max(
                questions[curQIdx][0] + backtrack(curQIdx + questions[curQIdx][1] + 1),
                backtrack(curQIdx + 1),
            )

            return cache[curQIdx]

        return backtrack(0)


if __name__ == "__main__":
    # Needed locally if testing very large inputs (n up to 10^5) with top-down recursion
    sys.setrecursionlimit(200_000)

    sol = Solution()
    test_cases = [
        # (questions, expected)
        ([[3, 2], [4, 3], [4, 4], [2, 5]], 5),
        ([[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]], 7),
        ([[10, 5]], 10),
        ([[1, 0], [2, 0], [3, 0]], 6),  # brainpower = 0 edge case (take all)
        ([[21, 5], [92, 3], [74, 2], [39, 4], [58, 2], [5, 5], [49, 4], [65, 3]], 157),
        ([[100000, 1]] * 2000, 100000 * 1000),  # Larger stress test (exceeds default 1000 stack)
    ]

    for idx, (questions, expected) in enumerate(test_cases, start=1):
        actual = sol.mostPoints(questions)
        assert actual == expected, (
            f"Test {idx} failed: expected {expected}, got {actual}"
        )
        preview = questions if len(questions) <= 8 else f"[{len(questions)} questions]"
        print(f"Test {idx} passed: mostPoints({preview}) == {actual}")

    print("All tests passed!")
