# BUG REVIEW (upcode):
# - Core logic is correct for valid input (odd length, one single element).
# - Bug: empty list -> high = -1, loop skipped, nums[0] raises IndexError.
# - Note: `mid % 2 == 1` then `mid -= 1` is right; it keeps mid on an even index.
# - Fixed version: solution.py
class Solution:
    def singleNonDuplicate(self, nums):
        low, high = 0, len(nums) - 1

        while low < high:
            mid = low + (high - low) // 2

            if mid % 2 == 1:
                mid -= 1

            if nums[mid] == nums[mid + 1]:
                low = mid + 2
            else:
                high = mid
        return nums[low]
