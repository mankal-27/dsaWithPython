import random
from solution import Solution

s = Solution()
cases = [(([10, 5, 2, 7, 1, 9], 15), 4), (([-1, 0, 1], 0), 3), (([1, 2, 3], 7), 0),
         (([], 0), 0), (([5], 5), 1), (([0, 0, 0], 0), 3), (([1, -1, 5, -2, 3], 3), 4)]
for (nums, k), exp in cases:
    for f in (s.longest_subarray_brute, s.longest_subarray_optimized):
        assert f(nums, k) == exp, (f.__name__, nums, k)
for _ in range(500):
    a = [random.randint(-5, 5) for _ in range(random.randint(0, 12))]
    k = random.randint(-8, 8)
    assert s.longest_subarray_brute(a, k) == s.longest_subarray_optimized(a, k)
print("all passed")
