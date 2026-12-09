import math
import pytest
from solution import Solution

CASES = [(0, 0), (1, 1), (2, 1), (3, 1), (4, 2), (8, 2), (9, 3), (15, 3), (16, 4), (26, 5), (100, 10), (99, 9), (10**6, 1000)]


@pytest.mark.parametrize("x,expected", CASES)
def test_brute(x, expected):
    assert Solution().floor_sqrt_brute(x) == expected


@pytest.mark.parametrize("x,expected", CASES)
def test_optimized(x, expected):
    assert Solution().floor_sqrt_optimized(x) == expected


def test_matches_isqrt():
    for x in range(0, 500):
        assert Solution().floor_sqrt_optimized(x) == math.isqrt(x)
