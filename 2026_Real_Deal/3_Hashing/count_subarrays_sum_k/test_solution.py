import random
from solution import Solution

CASES = [
    ([1, 1, 1], 2, 2),
    ([1, 2, 3], 3, 2),
    ([1, -1, 0], 0, 3),
    ([], 0, 0),
    ([0, 0, 0], 0, 6),
    ([5], 5, 1),
    ([5], 4, 0),
    ([-1, -1, 1], 0, 1),
]


def test_cases():
    s = Solution()
    for nums, k, want in CASES:
        assert s.count_subarrays_brute(nums, k) == want
        assert s.count_subarrays_optimized(nums, k) == want


def test_random_agree():
    s = Solution()
    for _ in range(500):
        nums = [random.randint(-4, 4) for _ in range(random.randint(0, 12))]
        k = random.randint(-5, 5)
        assert s.count_subarrays_brute(nums, k) == s.count_subarrays_optimized(nums, k)
