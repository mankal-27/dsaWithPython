class Solution:
    def search_range_brute(self, nums, target):
        """Linear scan tracking first and last hit. O(n) time, O(1) space."""
        first = -1
        last = -1
        for index, value in enumerate(nums):
            if value == target:
                if first == -1:
                    first = index
                last = index
        return [first, last]

    def search_range_optimized(self, nums, target):
        """Two binary searches (lower bound, upper bound - 1). O(log n) time, O(1) space."""
        n = len(nums)

        def first_index_where(is_candidate):
            left = 0
            right = n - 1
            answer = n  # default: no element satisfies the condition
            while left <= right:
                mid = left + (right - left) // 2
                if is_candidate(nums[mid]):
                    answer = mid
                    right = mid - 1
                else:
                    left = mid + 1
            return answer

        first = first_index_where(lambda value: value >= target)  # lower bound
        if first == n or nums[first] != target:
            return [-1, -1]

        last = first_index_where(lambda value: value > target) - 1  # upper bound - 1
        return [first, last]
