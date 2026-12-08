class Solution:
    def search_brute(self, nums: list[int], target: int) -> bool:
        """Linear scan. O(n) time, O(1) space."""
        for value in nums:
            if value == target:
                return True
        return False

    def search_optimized(self, nums: list[int], target: int) -> bool:
        """Binary search; shrink both ends when they equal mid. O(log n) avg, O(n) worst."""
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return True

            # Duplicates hide which half is sorted: trim both ends.
            if nums[left] == nums[mid] == nums[right]:
                left += 1
                right -= 1
            elif nums[left] <= nums[mid]:  # left half sorted
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:  # right half sorted
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return False
