# 1201. Ugly Number III

- **Difficulty:** Medium
- **LeetCode Link:** [Ugly Number III](https://leetcode.com/problems/ugly-number-iii/description/)
- **Reference Solution Post:** [No Binary Search — Jump Close, Walk 4 Steps (Approach 1: Binary Search on the Count)](https://leetcode.com/problems/ugly-number-iii/solutions/8630156/no-binary-search-jump-close-walk-4-steps-9we3)
- **Interactive Explanation:** [explanation.html](explanation.html)

---

## Problem Statement

An **ugly number** is a positive integer that is divisible by `a`, `b`, or `c`.

Given four integers `n`, `a`, `b`, and `c`, return the `n`-th **ugly number**.

### Examples

1. **Input:** `n = 3, a = 2, b = 3, c = 5`  
   **Output:** `4`  
   **Explanation:** The ugly numbers are `2, 3, 4, 5, 6, 8, 9, 10, ...` — the 3rd is `4`.

2. **Input:** `n = 4, a = 2, b = 3, c = 4`  
   **Output:** `6`  
   **Explanation:** The ugly numbers are `2, 3, 4, 6, 8, 9, 10, 12, ...` — the 4th is `6`.

3. **Input:** `n = 5, a = 2, b = 11, c = 13`  
   **Output:** `10`  
   **Explanation:** The ugly numbers are `2, 4, 6, 8, 10, 11, 12, 13, ...` — the 5th is `10`.

### Constraints

- `1 <= n, a, b, c <= 10^9`
- `1 <= a * b * c <= 10^18`
- It is guaranteed that the result will be in the range `[1, 2 * 10^9]`.

---

## Approach 1: Binary Search on the Count

1. **Count Function via Inclusion-Exclusion:**  
   For any candidate integer $x$, the number of ugly numbers in $[1, x]$ is:
   $$\text{count}(x) = \left\lfloor\frac{x}{a}\right\rfloor + \left\lfloor\frac{x}{b}\right\rfloor + \left\lfloor\frac{x}{c}\right\rfloor - \left\lfloor\frac{x}{\operatorname{lcm}(a,b)}\right\rfloor - \left\lfloor\frac{x}{\operatorname{lcm}(a,c)}\right\rfloor - \left\lfloor\frac{x}{\operatorname{lcm}(b,c)}\right\rfloor + \left\lfloor\frac{x}{\operatorname{lcm}(a,b,c)}\right\rfloor$$

2. **Binary Search for Lower Bound:**  
   Because $\text{count}(x)$ is monotonically non-decreasing in $x$, we binary search for the **smallest** $x \in [1, \min(2 \cdot 10^9, n \cdot \min(a, b, c))]$ such that $\text{count}(x) \ge n$.

3. **Why the Smallest Valid $x$ is Always Ugly:**  
   If $x$ were not divisible by $a$, $b$, or $c$, then $\text{count}(x - 1) = \text{count}(x) \ge n$, contradicting that $x$ is the *smallest* such integer.

### Complexity

- **Time Complexity:** $O(\log(\max(a, b, c)) + \log(n \cdot \min(a, b, c)))$ — $O(\log(\max(a,b,c)))$ to precompute GCD/LCMs, plus at most $\lceil \log_2(2 \times 10^9) \rceil = 31$ binary search iterations of $O(1)$ work each.
- **Space Complexity:** $O(1)$.
