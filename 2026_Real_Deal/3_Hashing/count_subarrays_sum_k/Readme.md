# Count Subarrays With Sum K

## Problem
Given an integer array `nums` (may contain negatives and zeros) and an integer `k`, return the total number of contiguous subarrays whose sum equals `k`.

| Input | Output | Why |
|---|---|---|
| `[1, 1, 1], k=2` | `2` | `[1,1]` twice |
| `[1, 2, 3], k=3` | `2` | `[1,2]`, `[3]` |
| `[1, -1, 0], k=0` | `3` | `[1,-1]`, `[0]`, `[1,-1,0]` |

## Approaches
| | Brute force | Optimized (prefix sum + hash map) |
|---|---|---|
| Idea | For every start, extend the end keeping a running sum; count each time it equals `k` | `prefix[i] - prefix[j] = k` ⇒ add how many earlier prefixes equal `prefix[i] - k`; store the **count** of each prefix |
| Time | O(n²) | O(n) |
| Space | O(1) | O(n) |
| Method | `count_subarrays_brute` | `count_subarrays_optimized` |

Why not sliding window: needs all-positive numbers; negatives/zeros break it. Why counts, not first index: every earlier matching prefix is a distinct subarray.

## Dry run: `[1, 2, 3], k=3`
map starts `{0: 1}`

| i | num | prefix | needed = prefix-k | map[needed] | count | map update |
|---|---|---|---|---|---|---|
| 0 | 1 | 1 | -2 | 0 | 0 | 1→1 |
| 1 | 2 | 3 | 0 | 1 | 1 | 3→1 |
| 2 | 3 | 6 | 3 | 1 | 2 | 6→1 |

Answer: `2`.

## Bug review of `my_sol.py`
| Issue | Detail | Fix |
|---|---|---|
| Logic | No bugs found. `{0: 1}` seed counts subarrays starting at index 0; lookup happens **before** inserting the current prefix (so `k=0` doesn't count an empty subarray); counts accumulate duplicates correctly | none needed |
| Style | No brute force, name `subarraySum` not tied to folder | Restructured in `solution.py` |

Fixed/restructured version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
