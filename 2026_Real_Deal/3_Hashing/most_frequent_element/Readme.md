# Most Frequent Element

## Problem
Given an integer array `nums`, return the element that occurs most often. If several elements tie, return the **smallest** one. For an empty array return `None`.

| Input | Output | Why |
|---|---|---|
| `[1, 3, 2, 3, 1]` | `1` | 1 and 3 both appear twice, smaller wins |
| `[4, 4, 2, 2, 9]` | `2` | tie between 2 and 4 |
| `[5]` | `5` | single element |
| `[]` | `None` | nothing to return |

## Approaches
| | Brute force | Optimized |
|---|---|---|
| Idea | For every element, scan the whole array to count it | One pass builds a hash map `value -> count`, one pass over the map picks the best |
| Tie-break | `count == best_count and candidate < best_elem` | `count == best_count and elem < best_elem` |
| Time | O(n²) | O(n) |
| Space | O(1) | O(k), k = distinct values |
| Method | `most_frequent_brute` | `most_frequent_optimized` |

## Dry run: `[1, 3, 2, 3, 1]`
| Step | Action | freq map | best_elem | best_count |
|---|---|---|---|---|
| 1-5 | count each value | `{1:2, 3:2, 2:1}` | – | 0 |
| 6 | elem=1, count=2 > 0 | | 1 | 2 |
| 7 | elem=3, count=2 == 2 but 3 < 1 false | | 1 | 2 |
| 8 | elem=2, count=1 < 2 | | 1 | 2 |

Answer: `1`.

## Bug review of `my_sol.py`
| Issue | Detail | Fix |
|---|---|---|
| Wrong tie-break | `elem < max_freq` compares a value to a **frequency**. For `[4,4,2,2]` max_freq=2, so `2 < 2` is False and it returns `4` instead of `2`; it can also wrongly replace the answer. | Use `elem < best_elem` |
| Misc | `best_elem = nums[0]` default hides the intent; use `None` and let the first entry set it. Method name typo `most_frequency_element`. | Fixed in `solution.py` |

Fixed version: [solution.py](solution.py).
