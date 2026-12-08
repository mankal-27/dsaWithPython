import pytest
from solution import Solution

CASES = [
    ([4, 5, 6, 7, 0, 1, 2], 0),
    ([3, 4, 5, 1, 2], 1),
    ([1, 2, 3, 4, 5], 1),      # not rotated
    ([5, 1, 2, 3, 4], 1),
    ([2, 3, 4, 5, 1], 1),
    ([2, 1], 1),
    ([1, 2], 1),
    ([7], 7),
    ([-3, -2, -1, -5, -4], -5),
]


@pytest.mark.parametrize("nums,expected", CASES)
def test_brute(nums, expected):
    assert Solution().find_min_brute(nums) == expected


@pytest.mark.parametrize("nums,expected", CASES)
def test_optimized(nums, expected):
    assert Solution().find_min_optimized(nums) == expected
