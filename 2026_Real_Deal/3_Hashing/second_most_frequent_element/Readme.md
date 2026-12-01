# Second Most Frequent Element

## Problem
Given an integer array `arr`, return the element whose frequency is the **second highest distinct frequency**. If several elements share that frequency, return the **smallest**. If there is no second frequency (empty array, or every element has the same count) return `-1`.

| Input | Output | Why |
|---|---|---|
| `[1, 1, 1, 2, 2, 3]` | `2` | freqs 3, 2, 1 -> second is 2 (element 2) |
| `[1, 2, 2, 3, 3, 4]` | `1` | freqs 2, 2, 1 -> second freq 1, elements 1 and 4, smaller is 1 |
| `[4, 4, 5, 5]` | `-1` | only one distinct frequency |
| `[]` | `-1` | nothing to return |

## Approaches
| | Brute force | Optimized |
|---|---|---|
| Idea | For each element scan the array to count it, collect distinct counts, sort descending, take the 2nd, then scan again for the smallest element with that count | One pass builds `value -> count`; one pass over counts tracks `max_freq` and `second_freq`; one pass picks the smallest element with `second_freq` |
| Time | O(n²) | O(n) |
| Space | O(n) | O(k), k = distinct values |
| Method | `second_most_frequent_brute` | `second_most_frequent_optimized` |

## Dry run: `[1, 2, 2, 3, 3, 4]`
| Step | count | max_freq | second_freq | Note |
|---|---|---|---|---|
| start | – | 0 | 0 | freq = `{1:1, 2:2, 3:2, 4:1}` |
| 1 | 1 | 1 | 0 | 1 > 0: second=0, max=1 |
| 2 | 2 | 2 | 1 | 2 > 1: second=1, max=2 |
| 3 | 2 | 2 | 1 | equal to max, skipped |
| 4 | 1 | 2 | 1 | 1 < 2 but not > second |

second_freq = 1 -> elements {1, 4} -> smallest = `1`.

## Bug review of `my_sol.py`
| Issue | Detail | Fix |
|---|---|---|
| Missing `self` | Method inside a class has no `self`; calling on an instance raises `TypeError` | Add `self` |
| Inconsistent empty result | Returns `None` for empty but `-1` for "no second" | Return `-1` for both |
| Logic | Two-variable tracking is correct | Kept |

Fixed version: [solution.py](solution.py).
