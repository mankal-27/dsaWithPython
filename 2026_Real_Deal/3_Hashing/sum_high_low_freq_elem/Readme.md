# Sum of Highest and Lowest Frequency

## Problem
Given an integer array `arr`, find the **highest** frequency and the **lowest** frequency among its distinct elements, and return their **sum**. Empty array -> `0`.

| Input | Output | Why |
|---|---|---|
| `[1, 2, 2, 3, 3, 3]` | `4` | freqs 1, 2, 3 -> 3 + 1 |
| `[5, 5, 5]` | `6` | one value, freq 3 is both highest and lowest -> 3 + 3 |
| `[1, 2, 3]` | `2` | all freq 1 -> 1 + 1 |
| `[]` | `0` | nothing to count |

## Approaches
| | Brute force | Optimized |
|---|---|---|
| Idea | For each element scan the whole array to count it; track the max and min count | One pass builds `value -> count`; one pass over the counts tracks max and min |
| Time | O(n²) | O(n) |
| Space | O(1) | O(k), k = distinct values |
| Method | `sum_high_low_freq_brute` | `sum_high_low_freq_optimized` |

## Dry run: `[1, 2, 2, 3, 3, 3]`
| Step | count | highest | lowest | Note |
|---|---|---|---|---|
| start | – | 0 | 6 | freq = `{1:1, 2:2, 3:3}`, lowest starts at `len(arr)` |
| 1 | 1 | 1 | 1 | both updated |
| 2 | 2 | 2 | 1 | highest updated |
| 3 | 3 | 3 | 1 | highest updated |

Answer = 3 + 1 = `4`.

## Bug review of `my_sol.py`
| Issue | Detail | Fix |
|---|---|---|
| Logic | `min_freq = len(arr)` is a valid upper bound (no count can exceed `n`) and max starts at 0 | Kept |
| Empty array | Returns `0 + 0 = 0` – correct by accident of initial values | Made explicit with an early `return 0` |
| Two `if`s | Fine, both checks are independent | Kept (could use `max`/`min`) |

No real bugs found. Cleaned-up version with brute force + optimized: [solution.py](solution.py).
