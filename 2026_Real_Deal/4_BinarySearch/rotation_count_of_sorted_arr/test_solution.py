import pytest
from solution import Solution

CASES = [
    ([4, 5, 6, 7, 0, 1, 2], 4),
    ([3, 4, 5, 1, 2], 3),
    ([1, 2, 3, 4, 5], 0),      # not rotated
    ([5, 1, 2, 3, 4], 1),
    ([2, 3, 4, 5, 1], 4),
    ([2, 1], 1),
    ([1, 2], 0),
    ([7], 0),
    ([-3, -2, -1, -5, -4], 3),
]


@pytest.mark.parametrize("nums,expected", CASES)
def test_brute(nums, expected):
    assert Solution().find_rotation_count_brute(nums) == expected


@pytest.mark.parametrize("nums,expected", CASES)
def test_optimized(nums, expected):
    assert Solution().find_rotation_count_optimized(nums) == expected
