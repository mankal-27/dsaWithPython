import pytest
from solution import Solution

CASES = [
    ([-1, 0, 3, 5, 9, 12], 9, 4),
    ([-1, 0, 3, 5, 9, 12], 2, -1),
    ([5], 5, 0),
    ([5], 3, -1),
    ([], 1, -1),
    ([1, 2, 3, 4], 1, 0),
    ([1, 2, 3, 4], 4, 3),
    ([1, 2, 3, 4], 0, -1),
    ([1, 2, 3, 4], 10, -1),
]


@pytest.mark.parametrize("nums,target,expected", CASES)
def test_brute(nums, target, expected):
    assert Solution().search_brute(nums, target) == expected


@pytest.mark.parametrize("nums,target,expected", CASES)
def test_optimized(nums, target, expected):
    assert Solution().search_optimized(nums, target) == expected
