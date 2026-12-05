class Solution:
    def search_brute(self, nums, target):
        """Linear scan. O(n) time, O(1) space."""
        for index, value in enumerate(nums):
            if value == target:
                return index
        return -1

    def search_optimized(self, nums, target):
        """Binary search. O(log n) time, O(1) space."""
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
