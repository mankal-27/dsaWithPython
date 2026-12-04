# Longest Subarray With Sum K

## Problem
Given an integer array `nums` (may contain negatives and zeros) and an integer `k`, return the length of the longest contiguous subarray whose sum equals `k`. Return `0` if none exists.

| Input | Output | Why |
|---|---|---|
| `[10, 5, 2, 7, 1, 9], k=15` | `4` | `5+2+7+1` |
| `[-1, 0, 1], k=0` | `3` | whole array |
| `[1, 2, 3], k=7` | `0` | no subarray sums to 7 |

## Approaches
| | Brute force | Optimized (prefix sum + hash map) |
|---|---|---|
| Idea | For every start, extend the end keeping a running sum; record length when it equals `k` | `prefix[i] - prefix[j] = k` ⇒ look up `prefix[i] - k` among earlier prefixes; store only the **first** index of each prefix for max length |
| Time | O(n²) | O(n) |
| Space | O(1) | O(n) |
| Method | `longest_subarray_brute` | `longest_subarray_optimized` |

Why not sliding window: it needs all-positive numbers; negatives break the "shrink when too big" logic. The hash map works for any values.

## Dry run: `[10, 5, 2, 7, 1, 9], k=15`
map starts `{0: -1}`

| i | num | prefix | needed = prefix-k | in map? | length | longest | map update |
|---|---|---|---|---|---|---|---|
| 0 | 10 | 10 | -5 | no | – | 0 | add 10→0 |
| 1 | 5 | 15 | 0 | yes (-1) | 1-(-1)=2 | 2 | add 15→1 |
| 2 | 2 | 17 | 2 | no | – | 2 | add 17→2 |
| 3 | 7 | 24 | 9 | no | – | 2 | add 24→3 |
| 4 | 1 | 25 | 10 | yes (0) | 4-0=4 | 4 | add 25→4 |
| 5 | 9 | 34 | 19 | no | – | 4 | add 34→5 |

Answer: `4`.

## Bug review of `my_sol.py`
| Issue | Detail | Fix |
|---|---|---|
| Logic | No bugs found. `{0: -1}` seed handles subarrays starting at index 0; first-occurrence-only (`not in`) maximizes length; zeros/negatives work | none needed |
| Style | Missing `max()` use, no brute force, name inconsistent with folder | Restructured in `solution.py` |

Fixed/restructured version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
