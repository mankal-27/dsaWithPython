# Majority Element

## Problem Statement

| Item | Detail |
|---|---|
| Input | Array `nums` of size `n` |
| Output | The element appearing **more than ⌊n/2⌋ times** |
| Example 1 | `[3, 2, 3]` → `3` |
| Example 2 | `[2, 2, 1, 1, 1, 2, 2]` → `2` |
| Constraints | Majority element is guaranteed to exist (LeetCode 169) |

## Approaches

| | Brute Force | Better (Hash Map) | Optimized (Boyer-Moore) |
|---|---|---|---|
| Idea | For each element, count its occurrences | Count frequencies in a dict, return one with count > n/2 | Keep a candidate + counter; equal → +1, different → −1, counter 0 → new candidate. Majority survives all cancellations |
| Time | O(n²) | O(n) | O(n) |
| Space | O(1) | O(n) | O(1) |
| Explanation | Simple, slow | Fast, extra memory | Pairs of different elements cancel; majority has more than all others combined |

## Dry Run (Boyer-Moore)

`nums = [2, 2, 1, 1, 1, 2, 2]`

| Num | Candidate | Count | Note |
|---|---|---|---|
| 2 | 2 | 1 | count was 0, pick 2 |
| 2 | 2 | 2 | match |
| 1 | 2 | 1 | mismatch |
| 1 | 2 | 0 | mismatch |
| 1 | 1 | 1 | count 0, new candidate |
| 2 | 1 | 0 | mismatch |
| 2 | 2 | 1 | count 0, new candidate |

Result: **2**

## Bug Review of `my_sol.py`

| Method | Verdict | Notes |
|---|---|---|
| `majorityElement` | Correct | Boyer-Moore + verification pass; returns -1 if no majority. O(n) / O(1) |
| `majorityElement1` | Works only under the guarantee | `nums.sort()` **mutates the caller's list**, is O(n log n), and returns `nums[n//2]` without verifying; wrong if no majority exists. Empty list → `IndexError` |

## Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Hash map | O(n) | O(n) |
| Boyer-Moore | O(n) | O(1) |
| Sort (user's 2nd) | O(n log n) | O(1) / O(n) copy |
