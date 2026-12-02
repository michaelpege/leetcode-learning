# 264. Ugly Number II

- **Difficulty:** Medium
- **LeetCode Link:** [Ugly Number II](https://leetcode.com/problems/ugly-number-ii/description/)
- **Interactive Explanation:** [explanation.html](explanation.html)

---

## Problem Statement

An **ugly number** is a positive integer whose prime factors are limited to `2`, `3`, and `5`.

Given an integer `n`, return the `n`-th **ugly number**.

### Examples

1. **Input:** `n = 10`  
   **Output:** `12`  
   **Explanation:** `[1, 2, 3, 4, 5, 6, 8, 9, 10, 12]` is the sequence of the first 10 ugly numbers.

2. **Input:** `n = 1`  
   **Output:** `1`  
   **Explanation:** `1` has no prime factors, therefore all of its prime factors are limited to `2`, `3`, and `5`.

### Constraints

- `1 <= n <= 1690`

> **Note vs. [1201. Ugly Number III](../1201-medium-ugly-number-iii/README.md):**  
> In **Ugly Number II (264)**, a number's prime factors must be **only** `2`, `3`, or `5` (so `14 = 2 × 7` is *not* ugly, while `1` *is*). In **Ugly Number III (1201)**, a number only needs to be divisible by *at least one* of `a`, `b`, or `c`.

---

## Approach: Min-Heap + Deduplication Set

1. **Generative Property (Closure under ×2, ×3, ×5):**  
   Every ugly number greater than `1` is formed by multiplying a smaller ugly number by `2`, `3`, or `5`. Starting from `1`, we can generate all ugly numbers in a graph/BFS-like expansion.

2. **Always Pop the Smallest with a Min-Heap:**  
   Because `2x`, `3x`, `5x` are not generated in globally sorted order (e.g., `1 × 5 = 5` is generated before `2 × 2 = 4`), we store candidates in a **min-heap** (`heapq`). Popping `n` times guarantees we extract the ugly numbers in strictly increasing order, so the `n`-th popped element is the answer.

3. **Deduplication with a Hash Table (`seen`):**  
   Different paths can produce the same ugly number (e.g., `2 × 3 = 6` and `3 × 2 = 6`). Tracking every generated value in `seen` ensures each ugly number is pushed into the heap **at most once**.

### Complexity

- **Time Complexity:** $O(n \log n)$ — we perform `n` pops and at most `3n` pushes on a min-heap whose size is $O(n)$, each costing $O(\log n)$, with $O(1)$ average hash lookups.
- **Space Complexity:** $O(n)$ — `seen` holds at most $O(n)$ generated candidates and `heap` holds at most $O(n)$ frontier elements.
