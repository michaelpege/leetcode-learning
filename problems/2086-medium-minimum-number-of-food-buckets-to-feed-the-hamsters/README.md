# 2086. Minimum Number of Food Buckets to Feed the Hamsters

- **Difficulty:** Medium
- **LeetCode Link:** [Minimum Number of Food Buckets to Feed the Hamsters](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/description/)
- **Interactive Explanation:** [explanation.html](explanation.html)

---

## Problem Statement

You are given a **0-indexed** string `hamsters` where `hamsters[i]` is either:

- `'H'` indicating that there is a hamster at index `i`, or
- `'.'` indicating that index `i` is empty.

You will add some number of food buckets at the empty indices in order to feed the hamsters. A hamster can be fed if there is at least one food bucket to its left or to its right. More formally, a hamster at index `i` can be fed if you place a food bucket at index `i - 1` **and/or** at index `i + 1`.

Return *the minimum number of food buckets you should **place at empty indices** to feed all the hamsters, or `-1` if it is impossible to feed all of them*.

### Examples

1. **Input:** `hamsters = "H..H"`  
   **Output:** `2`  
   **Explanation:** Place two food buckets at indices `1` and `2`. Placing only one bucket leaves one of the hamsters unfed.

2. **Input:** `hamsters = ".H.H."`  
   **Output:** `1`  
   **Explanation:** Place one food bucket at index `2` (feeds both hamsters at indices `1` and `3`).

3. **Input:** `hamsters = ".HHH."`  
   **Output:** `-1`  
   **Explanation:** Even if buckets are placed at indices `0` and `4`, the middle hamster at index `2` has no adjacent empty spot.

### Constraints

- `1 <= hamsters.length <= 10^5`
- `hamsters[i]` is either `'H'` or `'.'`.

---

## Approaches Implemented

### 1. Greedy Right-Feed / Future-Feed (`Solution`)
- Scan `hamsters` from left to right with index `i`.
- Skip empty cells (`hamsters[i] != 'H'`).
- Whenever an unfed hamster is found at `i`:
  1. **Prefer placing a bucket to its right (`i + 1`)** if `i + 1 < n` and `hamsters[i + 1] == '.'`. This feeds `i` *and* proactively feeds `i + 2` if there is a hamster there, so advance `i` by `3` (`i += 2` then `i += 1`).
  2. **Otherwise, fall back to placing a bucket to its left (`i - 1`)** if `i > 0` and `hamsters[i - 1] == '.'`. This only feeds `i`, so advance `i` by `1`.
  3. **Otherwise, return `-1`**: neither side is empty, so hamster `i` cannot be fed.

### 2. Math / Non-Overlapping Pattern Counting (`SolutionMath`)
- First check the **4 exhaustive impossibility cases** where a hamster has no empty neighbor:
  - `"HHH" in hamsters` (interior hamster trapped between two hamsters)
  - `hamsters.startswith("HH")` (leftmost hamster trapped)
  - `hamsters.endswith("HH")` (rightmost hamster trapped)
  - `hamsters == "H"` (single hamster with no empty space)
- If all hamsters can be fed, start with 1 bucket per hamster (`hamsters.count("H")`) and subtract 1 for every shared bucket. Because Python's `str.count("H.H")` counts **non-overlapping** left-to-right occurrences, it finds the exact maximum number of disjoint pairs of hamsters that can share a single bucket:
  $$\text{buckets} = \text{count}(\text{"H"}) - \text{count}(\text{"H.H"})$$

### Complexity

- **Time Complexity:** $O(n)$ for both approaches — `Solution` visits each index at most once; `SolutionMath` performs a constant number (6) of linear C-speed string scans.
- **Space Complexity:** $O(1)$ auxiliary space for both approaches — only scalar counters/indices are used with no extra array allocations.
