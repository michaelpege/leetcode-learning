# 2059. Minimum Operations to Convert Number

- **Difficulty:** Medium
- **LeetCode Link:** [Minimum Operations to Convert Number](https://leetcode.com/problems/minimum-operations-to-convert-number/description/)
- **Interactive Explanation:** [explanation.html](explanation.html)

---

## Problem Statement

You are given a **0-indexed** integer array `nums` containing **distinct** numbers, an integer `start`, and an integer `goal`. There is an integer `x` that is initially set to `start`, and you want to perform operations on `x` such that it is converted to `goal`.

You can perform the following operation repeatedly on the number `x`:

If `0 <= x <= 1000`, then for any index `i` in the array (`0 <= i < nums.length`), you can set `x` to any of the following:
- `x + nums[i]`
- `x - nums[i]`
- `x ^ nums[i]` (bitwise-XOR)

Note that you can use each `nums[i]` any number of times in any order. Operations that set `x` to be out of the range `0 <= x <= 1000` are valid, **but no more operations can be done afterward**.

Return the **minimum** number of operations needed to convert `x = start` into `goal`, and `-1` if it is not possible.

### Examples

1. **Input:** `nums = [2, 4, 12], start = 2, goal = 12`  
   **Output:** `2`  
   **Explanation:** We can go from `2 -> 0 -> 12` with the following 2 operations:
   - `2 - 2 = 0`
   - `0 + 12 = 12`

2. **Input:** `nums = [3, 5, 7], start = 0, goal = -4`  
   **Output:** `2`  
   **Explanation:** We can go from `0 -> 3 -> -4` with the following 2 operations:
   - `0 + 3 = 3`
   - `3 - 7 = -4`  
   Note that the last operation sets `x` out of the range `[0, 1000]`, which is valid because it hits `goal`.

3. **Input:** `nums = [2, 8, 16], start = 0, goal = 1`  
   **Output:** `-1`  
   **Explanation:** Every number in `nums` is even and `start = 0` is even. Adding, subtracting, or XORing even numbers always yields an even number, so `goal = 1` is unreachable.

### Constraints

- `1 <= nums.length <= 1000`
- `-10^9 <= nums[i], goal <= 10^9`
- `0 <= start <= 1000`
- `start != goal`
- All the integers in `nums` are distinct.

---

## Approach Implemented

### Breadth-First Search on Bounded State Space (`Solution`)
- Model every reachable integer `x` as a node in an **unweighted directed graph**, where each operation (`+`, `-`, `^` with any `num` in `nums`) is a unit-weight edge.
- Use a FIFO `deque` to explore states level-by-level by operation count `(x, ops)`. The first time we generate `next_x == goal`, `ops + 1` is guaranteed to be the **minimum** number of operations.
- **Crucial ordering:** Check `next_x == goal` **before** checking `0 <= next_x <= 1000`. That allows landing on an out-of-range `goal` (such as `-4` or `10^9`) on the final step while never enqueueing out-of-range states for further expansion.
- Maintain a `cache` (`set`) of visited states in `[0, 1000]` so each of the at most `1001` valid intermediate states is expanded at most once.

### Complexity

- **Time Complexity:** $O(M \cdot N)$ where $M = 1001$ (the size of `[0, 1000]`) and $N = \text{len}(\text{nums}) \le 1000$. Each of the at most $1001$ intermediate states is popped once and generates $3N$ transitions, at most $\approx 3 \times 10^6$ operations in the worst case.
- **Space Complexity:** $O(M) = O(1)$ — both `queue` and `cache` hold at most $1001$ distinct integers in `[0, 1000]`.
