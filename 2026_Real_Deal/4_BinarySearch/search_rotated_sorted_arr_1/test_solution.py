import pytest
from solution import Solution

CASES = [
    ([4, 5, 6, 7, 0, 1, 2], 0, 4),
    ([4, 5, 6, 7, 0, 1, 2], 3, -1),
    ([4, 5, 6, 7, 0, 1, 2], 4, 0),
    ([4, 5, 6, 7, 0, 1, 2], 2, 6),
    ([1, 2, 3, 4, 5], 4, 3),      # not rotated
    ([5, 1, 2, 3, 4], 1, 1),
    ([3, 1], 1, 1),
    ([1], 1, 0),
    ([1], 0, -1),
    ([], 1, -1),
]


@pytest.mark.parametrize("nums,k,expected", CASES)
def test_brute(nums, k, expected):
    assert Solution().search_brute(nums, k) == expected


@pytest.mark.parametrize("nums,k,expected", CASES)
def test_optimized(nums, k, expected):
    assert Solution().search_optimized(nums, k) == expected
