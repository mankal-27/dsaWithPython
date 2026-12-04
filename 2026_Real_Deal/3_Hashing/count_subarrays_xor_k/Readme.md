# Count Subarrays With XOR K

## Problem
Given an integer array `nums` and an integer `k`, return the number of contiguous subarrays whose XOR equals `k`.

| Input | Output | Why |
|---|---|---|
| `[4, 2, 2, 6, 4], k=6` | `4` | `[4,2]`, `[4,2,2,6]`, `[2,2,6]`, `[6]` |
| `[5, 6, 7, 8, 9], k=5` | `2` | `[5]`, `[5,6,7,8,9]` |
| `[3, 3], k=0` | `1` | `[3,3]` |

## Approaches
| | Brute force | Optimized (prefix xor + hash map) |
|---|---|---|
| Idea | For every start, extend the end keeping a running XOR; count each time it equals `k` | `prefix[i] ^ prefix[j] = k` ⇒ `prefix[j] = prefix[i] ^ k`; add how many earlier prefixes equal that; store the **count** of each prefix |
| Time | O(n²) | O(n) |
| Space | O(1) | O(n) |
| Method | `count_subarrays_brute` | `count_subarrays_optimized` |

Key trick: XOR is its own inverse (`a ^ a = 0`), so the XOR of a subarray = XOR of two prefixes. Same pattern as subarray sum k, with `^` replacing `+`/`-`.

## Dry run: `[4, 2, 2, 6, 4], k=6`
map starts `{0: 1}`

| i | num | prefix xor | needed = prefix^k | map[needed] | count | map update |
|---|---|---|---|---|---|---|
| 0 | 4 | 4 | 2 | 0 | 0 | 4→1 |
| 1 | 2 | 6 | 0 | 1 | 1 | 6→1 |
| 2 | 2 | 4 | 2 | 0 | 1 | 4→2 |
| 3 | 6 | 2 | 4 | 2 | 3 | 2→1 |
| 4 | 4 | 6 | 0 | 1 | 4 | 6→2 |

Answer: `4`.

## Bug review of `my_sol.py`
| Issue | Detail | Fix |
|---|---|---|
| Logic | No bugs found. `{0: 1}` seed handles subarrays starting at index 0; lookup happens **before** inserting the current prefix; frequencies (not indices) are stored so duplicates count correctly | none needed |
| Style | No brute force; name `subArrayWithXorK` is camelCase | Restructured in `solution.py` |

Fixed/restructured version: [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
