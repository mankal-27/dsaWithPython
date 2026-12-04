# Longest Zero-Sum Subarray

## Problem
Given an integer array `arr` (may contain negatives and zeros), return the length of the longest contiguous subarray whose sum is `0`. Return `0` if none exists.

| Input | Output | Why |
|---|---|---|
| `[15, -2, 2, -8, 1, 7, 10, 23]` | `5` | `-2+2-8+1+7` |
| `[1, 2, 3]` | `0` | no zero-sum subarray |
| `[0, 0, 0]` | `3` | whole array |

## Approaches
| | Brute force | Optimized (prefix sum + hash map) |
|---|---|---|
| Idea | For every start, extend the end keeping a running sum; record length when it is 0 | Equal prefix sums at `j < i` ⇒ `arr[j+1..i]` sums to 0. Store only the **first** index of each prefix for max length |
| Time | O(n²) | O(n) |
| Space | O(1) | O(n) |
| Method | `longest_zero_sum_brute` | `longest_zero_sum_optimized` |

## Dry run: `[15, -2, 2, -8, 1, 7, 10, 23]`
map starts `{0: -1}`

| i | num | prefix | seen before? | length | longest | map update |
|---|---|---|---|---|---|---|
| 0 | 15 | 15 | no | – | 0 | 15→0 |
| 1 | -2 | 13 | no | – | 0 | 13→1 |
| 2 | 2 | 15 | yes (0) | 2-0=2 | 2 | none (keep first) |
| 3 | -8 | 7 | no | – | 2 | 7→3 |
| 4 | 1 | 8 | no | – | 2 | 8→4 |
| 5 | 7 | 15 | yes (0) | 5-0=5 | 5 | none |
| 6 | 10 | 25 | no | – | 5 | 25→6 |
| 7 | 23 | 48 | no | – | 5 | 48→7 |

Answer: `5`.

## Bug review of `my_sol.py`
| # | Issue | Detail | Fix |
|---|---|---|---|
| 1 | Missing `self` | Method called on an instance raises `TypeError` | Add `self` |
| 2 | Misplaced `else` | `else` belongs to `if length > max_len`, so a repeated prefix gets its index **overwritten** with the later `i`, shrinking future lengths | Never update an existing prefix |
| 3 | New prefixes never stored | Insert only happens in that wrong `else`, so first-seen prefixes are not recorded | `else:` of the outer `if` stores `first_index[prefix] = i` |

Approach (prefix sum + first index, `{0: -1}` seed) is correct. Fixed version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
