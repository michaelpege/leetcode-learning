"""
LeetCode 3561: Resulting String After Adjacent Removals (Medium)
Approaches:
1. Solution: Optimal Single-Pass Stack (O(n) time, O(n) space)
2. SolutionLookahead: Stack + Adjacent Lookahead with Precomputed Ordinals (O(n) time, O(n) space)
"""


class Solution:
    def resultingString(self, s: str) -> str:
        stack: list[str] = []
        for c in s:
            # Consecutive in circular alphabet ('a'..'z') iff ASCII diff is 1 or 25 ('a' <-> 'z')
            if stack and abs(ord(stack[-1]) - ord(c)) in (1, 25):
                stack.pop()  # Remove the leftmost valid pair (stack[-1], c)
            else:
                stack.append(c)
        return "".join(stack)


class SolutionLookahead:
    def resultingString(self, s: str) -> str:
        def is_adj(c1: int, c2: int) -> bool:
            diff = abs(c1 - c2)
            return diff == 1 or diff == 25

        idx = 0
        s_ord = [ord(c) for c in s]
        res: list[int] = []

        while idx < len(s):
            if res and is_adj(res[-1], s_ord[idx]):
                res.pop()
                idx += 1
                continue

            # Equivalent to pushing s_ord[idx] and immediately popping it at idx + 1
            if idx < len(s) - 1 and is_adj(s_ord[idx], s_ord[idx + 1]):
                idx += 2
                continue

            res.append(s_ord[idx])
            idx += 1

        return "".join(chr(val) for val in res)


def _brute_force_leftmost(s: str) -> str:
    """Reference O(n^2) simulation literally removing the leftmost valid pair."""
    chars = list(s)
    changed = True
    while changed:
        changed = False
        for i in range(len(chars) - 1):
            if abs(ord(chars[i]) - ord(chars[i + 1])) in (1, 25):
                del chars[i : i + 2]
                changed = True
                break
    return "".join(chars)


if __name__ == "__main__":
    import random

    opt_sol = Solution()
    lookahead_sol = SolutionLookahead()

    test_cases = [
        # (s, expected)
        ("abc", "c"),              # Example 1: basic left-to-right removal
        ("adcb", ""),              # Example 2: cascading removal ("dc" exposes "ab")
        ("zadb", "db"),            # Example 3: circular wrap-around ("za")
        ("a", "a"),                # Single character
        ("az", ""),                # Circular pair 'a' and 'z'
        ("za", ""),                # Reverse circular pair 'z' and 'a'
        ("zaby", "by"),            # Leftmost rule matters: "za" removes before "ab", leaving "by"
        ("zbay", ""),              # Nested circular + normal cascade: "ba" -> "zy" -> ""
        ("aceg", "aceg"),          # No consecutive pairs
        ("abccba", "ca"),          # "ab" -> "ccba" -> "cb" removed -> "ca" (identical chars aren't consecutive)
        ("apqbc", "c"),            # "pq" removed -> "abc" -> "ab" removed -> "c"
        ("z" + "cb" * 5000 + "a", ""),  # Stress test: 10,002 chars cascading down to ""
    ]

    for idx, (s, expected) in enumerate(test_cases, start=1):
        actual_opt = opt_sol.resultingString(s)
        actual_look = lookahead_sol.resultingString(s)
        assert actual_opt == expected, (
            f"Test {idx} (Optimal) failed for {s!r}: expected {expected!r}, got {actual_opt!r}"
        )
        assert actual_look == expected, (
            f"Test {idx} (Lookahead) failed for {s!r}: expected {expected!r}, got {actual_look!r}"
        )
        preview = repr(s) if len(s) <= 16 else f"<str len={len(s)}>"
        print(f"Test {idx} passed: resultingString({preview}) == {actual_opt!r}")

    # Randomized differential test against literal leftmost O(n^2) brute force
    rng = random.Random(3561)
    for trial in range(200):
        length = rng.randint(1, 30)
        sample = "".join(rng.choice("abcdwxyz") for _ in range(length))
        ref = _brute_force_leftmost(sample)
        assert opt_sol.resultingString(sample) == ref, f"Mismatch on {sample!r}"
        assert lookahead_sol.resultingString(sample) == ref, f"Mismatch on {sample!r}"

    print("All 200 randomized differential tests passed!")
    print("All tests passed!")
