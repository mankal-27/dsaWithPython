class Solution:
    def search_insert_brute(self, nums, target):
        """Linear scan for first index with nums[i] >= target. O(n) time, O(1) space."""
        for index, value in enumerate(nums):
            if value >= target:
                return index
        return len(nums)

    def search_insert_optimized(self, nums, target):
        """Binary search for first index with nums[i] >= target. O(log n) time, O(1) space."""
        left = 0
        right = len(nums) - 1
        answer = len(nums)  # default: every element is < target, insert at the end

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] >= target:
                answer = mid      # candidate; look for an earlier one
                right = mid - 1
            else:
                left = mid + 1
        return answer
