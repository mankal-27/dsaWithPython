import pytest
from solution import Solution

CASES = [
    ([1, 2, 8, 10, 11, 12, 19], 9, 3),
    ([1, 2, 8, 10, 11, 12, 19], 19, 7),
    ([1, 2, 8, 10, 11, 12, 19], 0, 0),
    ([1, 2, 8, 10, 11, 12, 19], 8, 3),
    ([5], 3, 0),
    ([5], 5, 1),
    ([1, 3], 3, 2),
    ([], 4, 0),
    ([2, 2, 2, 2], 2, 4),
    ([1, 2, 2, 2, 3], 2, 4),
]


@pytest.mark.parametrize("nums,x,expected", CASES)
def test_brute(nums, x, expected):
    assert Solution().upper_bound_brute(nums, x) == expected


@pytest.mark.parametrize("nums,x,expected", CASES)
def test_optimized(nums, x, expected):
    assert Solution().upper_bound_optimized(nums, x) == expected
