import pytest
from solution import Solution

CASES = [
    ([5, 7, 7, 8, 8, 10], 8, (3, 4)),
    ([5, 7, 7, 8, 8, 10], 6, (-1, -1)),
    ([5, 7, 7, 8, 8, 10], 5, (0, 0)),
    ([5, 7, 7, 8, 8, 10], 10, (5, 5)),
    ([5, 7, 7, 8, 8, 10], 1, (-1, -1)),
    ([5, 7, 7, 8, 8, 10], 11, (-1, -1)),
    ([2, 2, 2, 2], 2, (0, 3)),
    ([5], 5, (0, 0)),
    ([5], 4, (-1, -1)),
    ([], 1, (-1, -1)),
]


@pytest.mark.parametrize("nums,x,expected", CASES)
def test_brute(nums, x, expected):
    assert Solution().search_range_brute(nums, x) == expected


@pytest.mark.parametrize("nums,x,expected", CASES)
def test_optimized(nums, x, expected):
    assert Solution().search_range_optimized(nums, x) == expected
