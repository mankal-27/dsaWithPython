# Floor Square Root

## Problem
Given a non-negative integer `x`, return the integer part of its square root (largest `r` with `r*r <= x`). Do not use `sqrt`.

| Input | Output | Why |
|---|---|---|
| `x=16` | `4` | 4*4 = 16 |
| `x=15` | `3` | 3*3 = 9 <= 15, 4*4 = 16 > 15 |
| `x=1` | `1` | 1*1 = 1 |
| `x=0` | `0` | 0*0 = 0 |

## Approaches
| | Brute force (linear scan) | Optimized (binary search on answer) |
|---|---|---|
| Idea | Try 1, 2, 3, ... until `i*i > x`; answer is the last `i` that fit | Search range `[1, x//2]`; if `mid*mid <= x` record `mid` and go right, else go left |
| Time | O(√x) | O(log x) |
| Space | O(1) | O(1) |
| Method | `floor_sqrt_brute` | `floor_sqrt_optimized` |

`x < 2` is returned directly (sqrt(0)=0, sqrt(1)=1). For `x >= 2` the root never exceeds `x // 2`, so that is the upper bound.

## Dry run: `x=26`

| step | low | high | mid | mid*mid | decision |
|---|---|---|---|---|---|
| 1 | 1 | 13 | 7 | 49 | 49 > 26 → high = 6 |
| 2 | 1 | 6 | 3 | 9 | 9 < 26 → answer = 3, low = 4 |
| 3 | 4 | 6 | 5 | 25 | 25 < 26 → answer = 5, low = 6 |
| 4 | 6 | 6 | 6 | 36 | 36 > 26 → high = 5 |
| end | 6 | 5 | | | low > high → return 5 |

Answer: `5`.

## Bug review of `my_sol.py`
| Check | Result |
|---|---|
| Base case `x < 2` | Correct |
| Range `[1, x//2]` | Correct |
| `sq == mid` | **BUG**: should be `sq == x`. `mid*mid == mid` only when `mid == 1` |
| `sq < mid` | **BUG**: should be `sq < x`. Never true for `mid >= 1`, so `high` always shrinks |
| Result | Always returns `1` for `x >= 2` (e.g. `16` → `1`, expected `4`) |

The approach (binary search, record the last mid that fits) is right; only the comparison target was wrong (`mid` instead of `x`). Bugs are commented in `my_sol.py`, fixed in [solution.py](solution.py). Tests: [test_solution.py](test_solution.py).
