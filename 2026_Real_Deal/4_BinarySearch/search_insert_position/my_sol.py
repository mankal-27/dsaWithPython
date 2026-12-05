# Review: no bugs found. Lower-bound binary search; handles [], target < all, target > all, duplicates.
class Solution:
    def searchInsert(self, nums, target):
        low = 0
        high = len(nums) - 1
        ans = len(nums)

        while(low <= high):
            mid = low + (high - low) // 2

            if nums[mid] >= target:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans