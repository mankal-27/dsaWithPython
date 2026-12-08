import pytest
from solution import Solution

CASES = [
    ([3, 4, 4, 7, 8, 10], 5, (4, 7)),
    ([3, 4, 4, 7, 8, 10], 4, (4, 4)),
    ([3, 4, 4, 7, 8, 10], 2, (-1, 3)),
    ([3, 4, 4, 7, 8, 10], 11, (10, -1)),
    ([3, 4, 4, 7, 8, 10], 3, (3, 3)),
    ([3, 4, 4, 7, 8, 10], 10, (10, 10)),
    ([5], 5, (5, 5)),
    ([5], 4, (-1, 5)),
    ([5], 6, (5, -1)),
    ([], 1, (-1, -1)),
    ([2, 2, 2], 2, (2, 2)),
]


@pytest.mark.parametrize("nums,x,expected", CASES)
def test_brute(nums, x, expected):
    assert Solution().get_floor_and_ceil_brute(nums, x) == expected


@pytest.mark.parametrize("nums,x,expected", CASES)
def test_optimized(nums, x, expected):
    assert Solution().get_floor_and_ceil_optimized(nums, x) == expected
