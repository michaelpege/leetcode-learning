"""
LeetCode 799: Champagne Tower (Medium)
Approach: 2D DP / Row-by-Row Overflow Simulation (Pascal's Triangle Flow)
"""


class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        # 102 x 102 safely covers query_row <= 99 plus writes to r + 1 == 100
        tower = [[0] * 102 for _ in range(102)]
        tower[0][0] = poured

        for r in range(query_row + 1):
            for c in range(r + 1):
                if tower[r][c] > 1:
                    excess = (tower[r][c] - 1.0) / 2.0
                    tower[r][c] = 1
                    tower[r + 1][c] += excess
                    tower[r + 1][c + 1] += excess

        return tower[query_row][query_glass]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        # (poured, query_row, query_glass, expected)
        (1, 1, 1, 0.0),
        (2, 1, 1, 0.5),
        (100000009, 33, 17, 1.0),
        (0, 0, 0, 0.0),
        (4, 2, 0, 0.25),
        (4, 2, 1, 0.5),
        (4, 2, 2, 0.25),
        (25, 6, 1, 0.1875),
    ]

    for idx, (poured, qr, qg, expected) in enumerate(test_cases, start=1):
        actual = sol.champagneTower(poured, qr, qg)
        assert abs(actual - expected) < 1e-9, (
            f"Test {idx} failed for ({poured}, {qr}, {qg}): "
            f"expected {expected}, got {actual}"
        )
        print(
            f"Test {idx} passed: champagneTower({poured}, {qr}, {qg}) == {actual:.5f}"
        )

    print("All tests passed!")
