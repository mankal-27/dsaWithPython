import random
from solution import Solution

s = Solution()
cases = [([15, -2, 2, -8, 1, 7, 10, 23], 5), ([1, 2, 3], 0), ([0, 0, 0], 3),
         ([], 0), ([0], 1), ([5], 0), ([1, -1], 2), ([3, 1, -4, 2, 5], 3)]
for arr, exp in cases:
    for f in (s.longest_zero_sum_brute, s.longest_zero_sum_optimized):
        assert f(arr) == exp, (f.__name__, arr)
for _ in range(500):
    a = [random.randint(-5, 5) for _ in range(random.randint(0, 12))]
    assert s.longest_zero_sum_brute(a) == s.longest_zero_sum_optimized(a)
print("all passed")
