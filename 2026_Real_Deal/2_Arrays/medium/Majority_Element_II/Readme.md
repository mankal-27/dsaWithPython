# Majority Element II

## Problem Statement

| Item | Detail |
|---|---|
| Input | Array `nums` of size `n` |
| Output | All elements appearing **more than ⌊n/3⌋ times** |
| Example 1 | `[3, 2, 3]` → `[3]` |
| Example 2 | `[1, 1, 1, 3, 3, 2, 2, 2]` → `[1, 2]` |
| Key fact | At most **2** such elements can exist (3 × (⌊n/3⌋+1) > n) |

## Approaches

| | Brute Force | Better (Hash Map) | Optimized (Extended Boyer-Moore) |
|---|---|---|---|
| Idea | For each distinct value, count occurrences with a scan | Count frequencies in a dict, keep those with count > n/3 | Keep 2 candidates + 2 counters; match → +1, empty slot → take it, otherwise decrement both. Verify in a 2nd pass |
| Time | O(n²) | O(n) | O(n) |
| Space | O(1) | O(n) | O(1) |
| Explanation | Simple, slow | Fast, extra memory | Each decrement cancels 3 distinct values, so anything > n/3 survives as a candidate |

## Dry Run (Boyer-Moore)

`nums = [1, 1, 1, 3, 3, 2, 2, 2]`, threshold = 8 // 3 = 2

| Num | cand1 | cnt1 | cand2 | cnt2 | Note |
|---|---|---|---|---|---|
| 1 | 1 | 1 | – | 0 | cnt1 was 0, take 1 |
| 1 | 1 | 2 | – | 0 | match cand1 |
| 1 | 1 | 3 | – | 0 | match cand1 |
| 3 | 1 | 3 | 3 | 1 | cnt2 was 0, take 3 |
| 3 | 1 | 3 | 3 | 2 | match cand2 |
| 2 | 1 | 2 | 3 | 1 | no match, decrement both |
| 2 | 1 | 1 | 3 | 0 | decrement both |
| 2 | 1 | 1 | 2 | 1 | cnt2 was 0, take 2 |

Verify: count(1) = 3 > 2, count(2) = 3 > 2 → **[1, 2]**

## Bug Review of `my_sol.py`

| Issue | Severity | Notes |
|---|---|---|
| `threshold = len(nums) // 2` | **Wrong answer** | Must be `// 3`. With `// 2` it finds only a true majority: `[1,1,1,3,3,2,2,2]` returns `[]` instead of `[1, 2]` |
| `for c in {cand1, cand2}` | Minor | Set iteration order is not guaranteed, so output order may vary; sort the result if order matters |
| Voting logic | Correct | Match checks before empty-slot checks, `None` guarded, verification pass present |

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Hash map | O(n) | O(n) |
| Boyer-Moore | O(n) | O(1) |
