import pytest
from solution import Solution

CASES = [
    ([1, 1, 2, 3, 3, 4, 4, 8, 8], 2),
    ([3, 3, 7, 7, 10, 11, 11], 10),
    ([1, 2, 2, 3, 3], 1),
    ([1, 1, 2, 2, 3], 3),
    ([5], 5),
    ([1, 1, 2], 2),
    ([], -1),
]


@pytest.mark.parametrize("nums,expected", CASES)
def test_brute(nums, expected):
    assert Solution().single_non_duplicate_brute(nums) == expected


@pytest.mark.parametrize("nums,expected", CASES)
def test_optimized(nums, expected):
    assert Solution().single_non_duplicate_optimized(nums) == expected
