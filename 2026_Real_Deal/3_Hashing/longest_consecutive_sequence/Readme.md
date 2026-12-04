# Longest Consecutive Sequence

## Problem
Given an integer array `nums`, return the length of the longest sequence of consecutive integers (e.g. 1,2,3,4). Elements may appear in any order in the array.

| Input | Output | Why |
|---|---|---|
| `[100, 4, 200, 1, 3, 2]` | `4` | `1,2,3,4` |
| `[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]` | `9` | `0..8` (duplicate 0 ignored) |
| `[]` | `0` | nothing to count |

## Approaches
| | Brute force | Sorting | Optimized (hash set) |
|---|---|---|---|
| Idea | For each element, keep checking `x+1, x+2, ...` by scanning the list | Dedupe, sort, count runs where `a[i] == a[i-1]+1` | Put values in a set; only start from `x` where `x-1` is absent, then walk up |
| Time | O(n³) worst (O(n²) with a set) | O(n log n) | O(n) |
| Space | O(1) | O(n) | O(n) |
| Method | `longest_consecutive_brute` | `longest_consecutive_sorting` | `longest_consecutive_optimized` |

Why O(n): each number is walked over only once, since the inner `while` runs only from a sequence start.

## Dry run: `[100, 4, 200, 1, 3, 2]`
set = `{100, 4, 200, 1, 3, 2}`

| value | `value-1` in set? | Start? | Walk | Length | longest |
|---|---|---|---|---|---|
| 100 | no (99) | yes | 100 | 1 | 1 |
| 4 | yes (3) | no | – | – | 1 |
| 200 | no | yes | 200 | 1 | 1 |
| 1 | no (0) | yes | 1,2,3,4 | 4 | 4 |
| 3 | yes | no | – | – | 4 |
| 2 | yes | no | – | – | 4 |

Answer: `4`.

## Bug review of `my_sol.py`
| Issue | Detail | Fix |
|---|---|---|
| Stores `curr`, not `streak` | `if curr > longest: longest = curr` tracks the last value of the run, not its length. `[100, 101]` returns `101` instead of `2`; Example 1 passes only by coincidence (`curr=4`, length 4) | `longest = max(longest, streak)` |
| Approach | Set + "only start at sequence beginning" is correct and O(n) | Kept |

Fixed version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
