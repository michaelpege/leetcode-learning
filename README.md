# LeetCode Practice

A structured personal repository for practicing LeetCode problems, complete with clean implementations and interactive HTML visual explanations for every problem.

## Repository Structure

```text
leetcode/
├── AGENTS.md                         # Instructions & standards for AI agents
├── README.md                         # Problem index (this file)
└── problems/
    └── <NNNN>-<difficulty>-<slug>/
        ├── README.md                 # Problem notes & summary
        ├── solution.py               # Runnable solution + tests
        └── explanation.html          # Self-contained interactive HTML walkthrough
```

## Problem Index

| # | Difficulty | Problem | Approach | Solution | Explanation |
| :-: | :-: | --- | --- | :-: | :-: |
| 264 | Medium | [Ugly Number II](https://leetcode.com/problems/ugly-number-ii/description/) | Min-Heap + Deduplication Hash Table | [solution.py](problems/0264-medium-ugly-number-ii/solution.py) | [explanation.html](problems/0264-medium-ugly-number-ii/explanation.html) |
| 799 | Medium | [Champagne Tower](https://leetcode.com/problems/champagne-tower/description/) | 2D DP / Row-by-Row Overflow Simulation | [solution.py](problems/0799-medium-champagne-tower/solution.py) | [explanation.html](problems/0799-medium-champagne-tower/explanation.html) |
| 1201 | Medium | [Ugly Number III](https://leetcode.com/problems/ugly-number-iii/) | Binary Search on the Count (Inclusion-Exclusion) | [solution.py](problems/1201-medium-ugly-number-iii/solution.py) | [explanation.html](problems/1201-medium-ugly-number-iii/explanation.html) |
| 2059 | Medium | [Minimum Operations to Convert Number](https://leetcode.com/problems/minimum-operations-to-convert-number/description/) | BFS on Bounded State Space (`[0, 1000]`) | [solution.py](problems/2059-medium-minimum-operations-to-convert-number/solution.py) | [explanation.html](problems/2059-medium-minimum-operations-to-convert-number/explanation.html) |
| 2086 | Medium | [Minimum Number of Food Buckets to Feed the Hamsters](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/description/) | Greedy Right-Feed & Math Pattern (`count("H") - count("H.H")`) | [solution.py](problems/2086-medium-minimum-number-of-food-buckets-to-feed-the-hamsters/solution.py) | [explanation.html](problems/2086-medium-minimum-number-of-food-buckets-to-feed-the-hamsters/explanation.html) |
| 2140 | Medium | [Solving Questions With Brainpower](https://leetcode.com/problems/solving-questions-with-brainpower/description/) | Top-Down DP (Cached Backtracking / Memoization) | [solution.py](problems/2140-medium-solving-questions-with-brainpower/solution.py) | [explanation.html](problems/2140-medium-solving-questions-with-brainpower/explanation.html) |
| 2256 | Medium | [Minimum Average Difference](https://leetcode.com/problems/minimum-average-difference/description/) | Prefix Sum Array & O(1) Running Prefix + Total Sum | [solution.py](problems/2256-medium-minimum-average-difference/solution.py) | [explanation.html](problems/2256-medium-minimum-average-difference/explanation.html) |
| 3561 | Medium | [Resulting String After Adjacent Removals](https://leetcode.com/problems/resulting-string-after-adjacent-removals/description/) | Single-Pass Stack (LIFO) | [solution.py](problems/3561-medium-resulting-string-after-adjacent-removals/solution.py) | [explanation.html](problems/3561-medium-resulting-string-after-adjacent-removals/explanation.html) |

## How to Use

1. Open any problem's `explanation.html` directly in your browser to explore the intuition, visual diagrams, and interactive step-by-step simulator.
2. Run a problem's solution tests locally:
   ```bash
   python problems/1201-medium-ugly-number-iii/solution.py
   ```
3. See [AGENTS.md](AGENTS.md) for the exact conventions used to organize problems and author HTML explanation artifacts.
