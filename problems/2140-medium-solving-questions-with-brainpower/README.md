# 2140. Solving Questions With Brainpower

- **Difficulty:** Medium
- **LeetCode Link:** [Solving Questions With Brainpower](https://leetcode.com/problems/solving-questions-with-brainpower/description/)
- **Interactive Explanation:** [explanation.html](explanation.html)

---

## Problem Statement

You are given a **0-indexed** 2D integer array `questions` where `questions[i] = [points_i, brainpower_i]`.

You must process the questions **in order** (starting from index `0`) and decide whether to **solve** or **skip** each question:

- **Solve** question `i`: earn `points_i` points, and skip the next `brainpower_i` questions (jumping to `i + brainpower_i + 1`).
- **Skip** question `i`: earn `0` points, and move to the next question (`i + 1`).

Return the **maximum** points you can earn for the exam.

### Examples

1. **Input:** `questions = [[3, 2], [4, 3], [4, 4], [2, 5]]`  
   **Output:** `5`  
   **Explanation:** Solve question `0` (`3` pts, skip `1` & `2`) and question `3` (`2` pts) → `3 + 2 = 5`.

2. **Input:** `questions = [[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]]`  
   **Output:** `7`  
   **Explanation:** Skip question `0`, solve question `1` (`2` pts, skip `2` & `3`), and solve question `4` (`5` pts) → `2 + 5 = 7`.

### Constraints

- `1 <= questions.length <= 10^5`
- `questions[i].length == 2`
- `1 <= points_i, brainpower_i <= 10^5`

---

## Approach: Top-Down DP (Cached Backtracking / Memoization)

1. **State Definition:**  
   Let `backtrack(i)` be the maximum points earnable starting from question index `i` through the end of the exam.

2. **Recurrence (Take vs. Skip):**  
   At each index `i < len(questions)`, we choose the better of two options:
   $$\text{backtrack}(i) = \max\Big(\underbrace{\text{points}_i + \text{backtrack}(i + \text{brainpower}_i + 1)}_{\text{Solve question } i},\;\; \underbrace{\text{backtrack}(i + 1)}_{\text{Skip question } i}\Big)$$
   with base case $\text{backtrack}(i) = 0$ for any $i \ge n$.

3. **Memoization (`cache`):**  
   Multiple decision paths land on the same suffix index `i` (overlapping subproblems). Caching `cache[i]` guarantees each index `0..n-1` is computed **at most once**, collapsing exponential $O(2^n)$ backtracking down to linear $O(n)$.

### Complexity

- **Time Complexity:** $O(n)$ — each of the `n` states `curQIdx ∈ [0, n - 1]` is solved once, doing $O(1)$ work per state.
- **Space Complexity:** $O(n)$ — `cache` stores up to `n` entries and the recursion call stack can reach depth `n`.

> **Python Recursion Limit Note:** Because `n` can be up to `10^5`, pure top-down recursion can exceed Python's default recursion limit (`1000`) on large inputs unless `sys.setrecursionlimit` is raised (or converted to an iterative bottom-up DP loop from `n - 1` down to `0`).
