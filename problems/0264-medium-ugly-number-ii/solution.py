"""
LeetCode 264: Ugly Number II (Medium)
Approach: Min-Heap (Priority Queue) + Deduplication Hash Table
"""

import heapq


class Solution:
    def nthUglyNumber(self, n: int) -> int:
        heap = [1]
        seen = {1: True}

        while n:
            # Always pop the smallest unvisited ugly number
            num = heapq.heappop(heap)

            # Generate next candidates by multiplying by 2, 3, and 5
            if num * 2 not in seen:
                heapq.heappush(heap, num * 2)
                seen[num * 2] = True
            if num * 3 not in seen:
                heapq.heappush(heap, num * 3)
                seen[num * 3] = True
            if num * 5 not in seen:
                heapq.heappush(heap, num * 5)
                seen[num * 5] = True

            n -= 1

        return num


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        # (n, expected)
        (1, 1),
        (2, 2),
        (7, 8),
        (10, 12),
        (11, 15),
        (15, 24),
        (100, 1536),
        (1690, 2123366400),  # Maximum constraint (largest 32-bit signed ugly number)
    ]

    for idx, (n, expected) in enumerate(test_cases, start=1):
        actual = sol.nthUglyNumber(n)
        assert actual == expected, (
            f"Test {idx} failed for n={n}: expected {expected}, got {actual}"
        )
        print(f"Test {idx} passed: nthUglyNumber({n}) == {actual}")

    print("All tests passed!")
