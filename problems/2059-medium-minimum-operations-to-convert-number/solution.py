"""
LeetCode 2059: Minimum Operations to Convert Number (Medium)
Approach: Breadth-First Search (BFS) on Bounded State Space [0, 1000]
Time Complexity: O(M * N), where M = 1001 (valid intermediate states) and N = len(nums)
Space Complexity: O(M) = O(1001) = O(1)
"""

from collections import deque


class Solution:
    def minimumOperations(self, nums: list[int], start: int, goal: int) -> int:
        queue = deque()
        cache = set()

        queue.append((start, 0))  # we start at state "start" and 0 operations done
        cache.add(start)  # make sure we don't recompute the state we alrd did
        while queue:
            x, ops = queue.popleft()
            for num in nums:
                for next_x in (x + num, x - num, x ^ num):
                    if next_x == goal:  # return early when answer found
                        return ops + 1
                    if 0 <= next_x <= 1000 and next_x not in cache:
                        cache.add(next_x)
                        queue.append((next_x, ops + 1))
        return -1


if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        # (nums, start, goal, expected, note)
        ([2, 4, 12], 2, 12, 2, "Example 1: 2 -> 0 -> 12"),
        ([3, 5, 7], 0, -4, 2, "Example 2: out-of-range negative goal (0 -> 3 -> -4)"),
        ([2, 8, 16], 0, 1, -1, "Example 3: parity invariant makes odd goal unreachable"),
        ([1], 0, 3, 3, "Single element repeated addition: 0 -> 1 -> 2 -> 3"),
        ([1], 0, 1001, 1001, "Boundary: reach 1000 then step out to 1001"),
        ([1], 0, 1002, -1, "Boundary: cannot continue after leaving [0, 1000]"),
        ([5, 10], 0, 1000000000, -1, "Large unreachable goal"),
        ([1000000000], 0, 1000000000, 1, "Single step directly to 10^9 goal"),
        ([1000000000, 1], 0, 1000000001, 2, "0 -> 1 -> 1000000001 via in-range intermediate"),
        ([-1, -2], 5, 10, 3, "Negative nums: 5 - (-2) = 7 -> 9 -> 10 (or 5 - (-2) = 7 -> 7 - (-2) = 9 -> 9 - (-1) = 10)"),
        ([7, 13], 2, 2 ^ 7 ^ 13, 2, "Bitwise XOR path: 2 -> 5 -> 8"),
    ]

    for idx, (nums, start, goal, expected, note) in enumerate(test_cases, start=1):
        actual = sol.minimumOperations(nums, start, goal)
        assert actual == expected, (
            f"Test {idx} ({note}) failed: expected {expected}, got {actual}"
        )
        print(f"Test {idx:02d} passed ({note}): output = {actual}")

    print("All tests passed!")
