# Missing Number

## Problem Statement

| Item | Detail |
|---|---|
| Input | Array `nums` of `n` distinct integers, each in range `[0, n]` |
| Output | The one number in `[0, n]` that is missing from `nums` |
| Example 1 | `[3, 0, 1]` → `2` |
| Example 2 | `[0, 1]` → `2` |
| Example 3 | `[9,6,4,2,3,5,7,0,1]` → `8` |
| Constraints | Values distinct; exactly one missing |

## Approaches

| | Brute Force | Optimized (Sum) | Optimized (XOR) |
|---|---|---|---|
| Idea | Put values in a set, test each `0..n` | `n(n+1)/2 - sum(nums)` | XOR indices `0..n` with all values; pairs cancel |
| Time | O(n) | O(n) | O(n) |
| Space | O(n) | O(1) | O(1) |
| Explanation | Simple, extra memory | Gap between expected and actual sum is the missing value | Avoids large sums in fixed-width languages |

## Dry Run (Sum)

`nums = [3, 0, 1]`, `n = 3`

| Step | Computation | Value |
|---|---|---|
| 1 | expected = 3·4/2 | 6 |
| 2 | actual = 3+0+1 | 4 |
| 3 | missing = 6 − 4 | **2** |

## Complexity

| | Best | Average | Worst |
|---|---|---|---|
| Brute force time | O(n) | O(n) | O(n) |
| Sum / XOR time | O(n) | O(n) | O(n) |
| Brute force space | O(n) | O(n) | O(n) |
| Sum / XOR space | O(1) | O(1) | O(1) |

## Bug Review of `my_sol.py`

| # | Finding | Detail |
|---|---|---|
| 1 | No bugs | Logic is correct for the stated constraints |
| 2 | Assumption | Fails if values are duplicated or out of `[0, n]`; fine here |
| 3 | Overflow | Not an issue in Python; in C++/Java use XOR or `long` |

Restructured version with brute force + optimized: [solution.py](solution.py)
