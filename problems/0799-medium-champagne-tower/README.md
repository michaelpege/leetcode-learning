# 799. Champagne Tower

- **Difficulty:** Medium
- **LeetCode Link:** [Champagne Tower](https://leetcode.com/problems/champagne-tower/description/)
- **Interactive Explanation:** [explanation.html](explanation.html)

---

## Problem Statement

We stack glasses in a pyramid, where row `0` has `1` glass, row `1` has `2` glasses, and so on up to `100` rows. Each glass holds `1` cup of champagne.

When champagne is poured into the top glass `(0, 0)`, any excess over `1` cup overflows equally to the two glasses immediately below it: `(r + 1, c)` and `(r + 1, c + 1)`.

Given `poured` cups poured into `(0, 0)`, return how full the glass at `(query_row, query_glass)` is (0-indexed).

### Examples

1. **Input:** `poured = 1, query_row = 1, query_glass = 1`  
   **Output:** `0.00000`  
   **Explanation:** The 1 cup fills `(0, 0)` with zero overflow, so `(1, 1)` remains empty.

2. **Input:** `poured = 2, query_row = 1, query_glass = 1`  
   **Output:** `0.50000`  
   **Explanation:** `(0, 0)` keeps `1.0` cup; the `1.0` excess splits into `0.5` for `(1, 0)` and `0.5` for `(1, 1)`.

3. **Input:** `poured = 100000009, query_row = 33, query_glass = 17`  
   **Output:** `1.00000`

### Constraints

- `0 <= poured <= 10^9`
- `0 <= query_glass <= query_row < 100`

---

## Approach: Bottom-Up Simulation / 2D DP (Pascal's Triangle Flow)

1. **Dump All `poured` Cups at the Top First:**  
   Instead of simulating cup-by-cup (which would TLE for `poured = 10^9`), place the entire `poured` volume into `tower[0][0]` at once. Because overflow is linear and additive, pouring all at once and propagating row-by-row produces the exact same final state as pouring drop-by-drop.

2. **Row-by-Row Overflow Propagation:**  
   For each row `r = 0 .. query_row` and glass `c = 0 .. r`:
   - If `tower[r][c] > 1`, compute `excess = (tower[r][c] - 1.0) / 2.0`.
   - Cap `tower[r][c] = 1`.
   - Add `excess` to both `tower[r + 1][c]` (bottom-left) and `tower[r + 1][c + 1]` (bottom-right).

3. **Direct Answer:**  
   Because row `query_row` is also capped at `1` during the loop, `tower[query_row][query_glass]` already holds the exact answer in `[0.0, 1.0]`.

### Complexity

- **Time Complexity:** $O(R^2)$ where $R = \text{query\_row} + 1 \le 100$ (at most $\frac{100 \times 101}{2} = 5{,}050$ iterations — completely independent of `poured`!).
- **Space Complexity:** $O(102^2) = O(1)$ fixed 2D table (can also be reduced to $O(R)$ with a single rolling row).
