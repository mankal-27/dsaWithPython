import random
from solution import Solution

s = Solution()
cases = [([100, 4, 200, 1, 3, 2], 4), ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9), ([], 0),
         ([5], 1), ([100, 101], 2), ([1, 1, 1], 1), ([-2, -1, 0, 5], 3)]
for nums, exp in cases:
    for f in (s.longest_consecutive_brute, s.longest_consecutive_sorting, s.longest_consecutive_optimized):
        assert f(nums) == exp, (f.__name__, nums)
for _ in range(500):
    a = [random.randint(-15, 15) for _ in range(random.randint(0, 20))]
    assert s.longest_consecutive_brute(a) == s.longest_consecutive_sorting(a) == s.longest_consecutive_optimized(a)
print("all passed")
