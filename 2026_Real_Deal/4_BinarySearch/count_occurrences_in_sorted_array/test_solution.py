import pytest
from solution import Solution

CASES = [
    ([5, 7, 7, 8, 8, 10], 8, 2),
    ([5, 7, 7, 8, 8, 10], 6, 0),
    ([5, 7, 7, 8, 8, 10], 5, 1),
    ([5, 7, 7, 8, 8, 10], 10, 1),
    ([5, 7, 7, 8, 8, 10], 1, 0),
    ([5, 7, 7, 8, 8, 10], 11, 0),
    ([2, 2, 2, 2], 2, 4),
    ([5], 5, 1),
    ([5], 4, 0),
    ([], 1, 0),
]


@pytest.mark.parametrize("nums, x, expected", CASES)
def test_brute(nums, x, expected):
    assert Solution().count_occurrences_brute(nums, x) == expected


@pytest.mark.parametrize("nums, x, expected", CASES)
def test_optimized(nums, x, expected):
    assert Solution().count_occurrences_optimized(nums, x) == expected
