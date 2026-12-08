import random
import pytest
from solution import Solution

CASES = [
    ([2, 5, 6, 0, 0, 1, 2], 0, True),
    ([2, 5, 6, 0, 0, 1, 2], 3, False),
    ([1, 0, 1, 1, 1], 0, True),
    ([1, 1, 1, 1, 1], 2, False),
    ([3, 1, 1], 3, True),
    ([1, 1, 3, 1], 3, True),
    ([5], 5, True),
    ([5], 4, False),
    ([], 1, False),
]


@pytest.mark.parametrize("nums,k,expected", CASES)
def test_brute(nums, k, expected):
    assert Solution().search_brute(nums, k) == expected


@pytest.mark.parametrize("nums,k,expected", CASES)
def test_optimized(nums, k, expected):
    assert Solution().search_optimized(nums, k) == expected


def test_random_rotations():
    rng = random.Random(1)
    for _ in range(3000):
        arr = sorted(rng.randint(0, 6) for _ in range(rng.randint(0, 9)))
        r = rng.randint(0, len(arr)) if arr else 0
        arr = arr[r:] + arr[:r]
        for k in range(-1, 8):
            assert Solution().search_optimized(arr, k) == (k in arr)
