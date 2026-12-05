import pytest
from solution import Solution

CASES = [
    ([1, 3, 5, 6], 5, 2),
    ([1, 3, 5, 6], 2, 1),
    ([1, 3, 5, 6], 7, 4),
    ([1, 3, 5, 6], 0, 0),
    ([1], 1, 0),
    ([1], 0, 0),
    ([1], 2, 1),
    ([], 4, 0),
    ([2, 2, 2, 2], 2, 0),
    ([1, 2, 2, 2, 3], 2, 1),
]


@pytest.mark.parametrize("nums,target,expected", CASES)
def test_brute(nums, target, expected):
    assert Solution().search_insert_brute(nums, target) == expected


@pytest.mark.parametrize("nums,target,expected", CASES)
def test_optimized(nums, target, expected):
    assert Solution().search_insert_optimized(nums, target) == expected
