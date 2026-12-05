import pytest
from solution import Solution

CASES = [
    ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
    ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
    ([], 0, [-1, -1]),
    ([1], 1, [0, 0]),
    ([1], 2, [-1, -1]),
    ([2, 2, 2, 2], 2, [0, 3]),
    ([2, 2, 3], 2, [0, 1]),  # catches the `low < high` bug in my_sol.py
    ([1, 2, 3], 3, [2, 2]),
    ([1, 2, 3], 1, [0, 0]),
    ([1, 2, 2, 2, 3], 2, [1, 3]),
    ([1, 3], 2, [-1, -1]),
]


@pytest.mark.parametrize("nums,target,expected", CASES)
def test_brute(nums, target, expected):
    assert Solution().search_range_brute(nums, target) == expected


@pytest.mark.parametrize("nums,target,expected", CASES)
def test_optimized(nums, target, expected):
    assert Solution().search_range_optimized(nums, target) == expected
