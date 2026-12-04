import random
from solution import Solution

CASES = [
    ([4, 2, 2, 6, 4], 6, 4),
    ([5, 6, 7, 8, 9], 5, 2),
    ([], 0, 0),
    ([0, 0, 0], 0, 6),
    ([5], 5, 1),
    ([5], 4, 0),
    ([3, 3], 0, 1),
]


def test_cases():
    s = Solution()
    for nums, k, want in CASES:
        assert s.count_subarrays_brute(nums, k) == want
        assert s.count_subarrays_optimized(nums, k) == want


def test_random_agree():
    s = Solution()
    for _ in range(500):
        nums = [random.randint(0, 15) for _ in range(random.randint(0, 12))]
        k = random.randint(0, 15)
        assert s.count_subarrays_brute(nums, k) == s.count_subarrays_optimized(nums, k)
