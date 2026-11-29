# Find the Repeating and Missing Number

## Problem Statement

| Item | Detail |
|---|---|
| Input | Array `nums` of size `n` holding values in `1..n` |
| Output | `[repeating, missing]` — the value appearing twice and the value that is absent |
| Example 1 | `[3, 1, 2, 5, 3]` → `[3, 4]` |
| Example 2 | `[1, 1]` → `[1, 2]` |
| Constraints | Exactly one value repeats (twice) and exactly one is missing |

## Approaches

| | Brute Force | Better (Frequency Array) | Optimized (Math) |
|---|---|---|---|
| Idea | For each `v` in `1..n`, count occurrences; 2 → repeating, 0 → missing | Count into `freq[1..n]`, scan for 2 and 0 | Let `a`=repeating, `b`=missing. `sum − n(n+1)/2 = a−b`; `sumSq − n(n+1)(2n+1)/6 = a²−b²`; divide → `a+b`; solve |
| Time | O(n²) | O(n) | O(n) |
| Space | O(1) | O(n) | O(1) |
| Explanation | Simple, slow | Fast, extra memory | Two equations, two unknowns; no extra memory |

## Dry Run (Optimized)

`nums = [3, 1, 2, 5, 3]`, `n = 5`

| Step | Computation | Value |
|---|---|---|
| Expected sum | 5·6/2 | 15 |
| Actual sum | 3+1+2+5+3 | 14 |
| `a − b` | 14 − 15 | −1 |
| Expected sq sum | 5·6·11/6 | 55 |
| Actual sq sum | 9+1+4+25+9 | 48 |
| `a² − b²` | 48 − 55 | −7 |
| `a + b` | −7 / −1 | 7 |
| `a` (repeating) | (−1 + 7)/2 | 3 |
| `b` (missing) | 3 − (−1) | 4 |

Result: **[3, 4]**

## Bug Review of `my_sol.py`

| Area | Verdict | Notes |
|---|---|---|
| Algorithm | Correct | Sum + sum-of-squares; returns `[repeating, missing]` |
| `// diff` | Safe under constraints | `diff = a − b ≠ 0` when one repeat + one miss exist; invalid input would raise `ZeroDivisionError` |
| Overflow | None | Python ints are unbounded (would matter in C++/Java) |
| `//` division | Safe | `a²−b²` is exactly divisible by `a−b`; `diff+total` is even |

No functional bugs; comments added in the file.

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Frequency array | O(n) | O(n) |
| Math (user's) | O(n) | O(1) |
