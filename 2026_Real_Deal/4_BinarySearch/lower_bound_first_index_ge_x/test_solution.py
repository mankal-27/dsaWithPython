import pytest
from solution import Solution

CASES = [
    ([1, 2, 8, 10, 11, 12, 19], 9, 3),
    ([1, 2, 8, 10, 11, 12, 19], 20, 7),
    ([1, 2, 8, 10, 11, 12, 19], 0, 0),
    ([1, 2, 8, 10, 11, 12, 19], 8, 2),
    ([5], 3, 0),
    ([5], 5, 0),
    ([5], 6, 1),
    ([1, 3], 3, 1),
    ([], 4, 0),
    ([2, 2, 2, 2], 2, 0),
    ([1, 2, 2, 2, 3], 2, 1),
]


@pytest.mark.parametrize("nums,x,expected", CASES)
def test_brute(nums, x, expected):
    assert Solution().lower_bound_brute(nums, x) == expected


@pytest.mark.parametrize("nums,x,expected", CASES)
def test_optimized(nums, x, expected):
    assert Solution().lower_bound_optimized(nums, x) == expected
