class Solution:
    def lower_bound_brute(self, nums, x):
        """Linear scan for first index with nums[i] >= x. O(n) time, O(1) space."""
        for index, value in enumerate(nums):
            if value >= x:
                return index
        return len(nums)

    def lower_bound_optimized(self, nums, x):
        """Binary search for first index with nums[i] >= x. O(log n) time, O(1) space."""
        left = 0
        right = len(nums) - 1
        answer = len(nums)  # default: every element is < x

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] >= x:
                answer = mid      # candidate; look for an earlier one
                right = mid - 1
            else:
                left = mid + 1
        return answer
