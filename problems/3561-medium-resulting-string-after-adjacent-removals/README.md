# 3561. Resulting String After Adjacent Removals

- **Difficulty:** Medium
- **LeetCode Link:** [Resulting String After Adjacent Removals](https://leetcode.com/problems/resulting-string-after-adjacent-removals/description/)
- **Interactive Explanation:** [explanation.html](explanation.html)

---

## Problem Statement

You are given a string `s` consisting of lowercase English letters.

You must repeatedly perform the following operation while the string `s` has at least two adjacent characters that are consecutive in the alphabet:

1. Remove the **leftmost pair** of adjacent characters in `s` that are **consecutive in the alphabet** (either `a` followed by `b`, or `b` followed by `a`).
2. Shift the remaining characters to the left to fill the gap.

Return the resulting string after no more operations can be performed.

> **Note:** Consider the alphabet as **circular**, meaning `'a'` and `'z'` are also consecutive (`|ord('a') - ord('z')| = 25`).

### Examples

1. **Input:** `s = "abc"`  
   **Output:** `"c"`  
   **Explanation:** Remove `"ab"`, leaving `"c"`. No further operations are possible.

2. **Input:** `s = "adcb"`  
   **Output:** `""`  
   **Explanation:** Remove `"dc"` → `"ab"`, then remove `"ab"` → `""`.

3. **Input:** `s = "zadb"`  
   **Output:** `"db"`  
   **Explanation:** Remove `"za"` (circular wrap-around) → `"db"`. Neither `'d'` nor `'b'` are consecutive, so stop.

### Constraints

- `1 <= s.length <= 10^5`
- `s` consists only of lowercase English letters (`'a'`–`'z'`).

---

## Approaches Implemented

### 1. Optimal Single-Pass Stack (`Solution`)
- Maintain a `stack` holding the **fully reduced prefix** of characters seen so far (invariant: `stack` never contains any consecutive adjacent pair).
- For each character `c` in `s`:
  - Check if `stack` is non-empty and `abs(ord(stack[-1]) - ord(c)) in (1, 25)`.
  - If yes, `stack.pop()` removes the leftmost consecutive pair `(stack[-1], c)`, which can immediately expose a new pair with the previous character on the next iteration.
  - Otherwise, `stack.append(c)`.
- Return `"".join(stack)`.

### 2. Stack + Lookahead with Precomputed Ordinals (`SolutionLookahead`)
- Precomputes `sOrd = [ord(c) for c in s]` and checks both `res[-1]` vs `sOrd[idx]` and `sOrd[idx]` vs `sOrd[idx + 1]` before pushing.
- Mathematically equivalent to `Solution`: skipping `(sOrd[idx], sOrd[idx + 1])` via `idx += 2` produces the exact same stack state as pushing `sOrd[idx]` and immediately popping it on the next character, while `Solution` avoids the extra `sOrd` list allocation, `chr()` conversion, and lookahead branch.

### Complexity

- **Time Complexity:** $O(n)$ — each character is pushed onto the stack at most once and popped at most once, with $O(1)$ arithmetic per step.
- **Space Complexity:** $O(n)$ — the stack holds up to $n$ characters in the worst case (when no pairs are removed); `SolutionLookahead` additionally allocates an `O(n)` ordinal list `sOrd`.
