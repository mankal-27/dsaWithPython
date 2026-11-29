from solution import Solution

CASES = [
    ([3, 2, 2, 3], 3),
    ([0, 1, 2, 2, 3, 0, 4, 2], 2),
    ([], 1),
    ([1, 1, 1], 1),
    ([1, 2, 3], 4),
    ([5], 5),
]

for method in ("remove_element_brute", "remove_element_optimized"):
    for nums, val in CASES:
        arr = nums[:]
        k = getattr(Solution(), method)(arr, val)
        assert k == len([x for x in nums if x != val]), (method, nums, val)
        assert sorted(arr[:k]) == sorted(x for x in nums if x != val), (method, nums, val)
print("all passed")
