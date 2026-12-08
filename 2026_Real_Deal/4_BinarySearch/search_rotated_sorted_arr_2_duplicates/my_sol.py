class Solution:
    def searchInARotatedSortedArray2(self, nums, k): # may contain duplicate values
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == k:
                return True

            # upcode review: no bugs found. Equal ends make the sorted half ambiguous, so shrink both.
            if nums[left] == nums[mid] and nums[mid] == nums[right]:
                left += 1
                right -= 1
                continue

            if nums[left] <= nums[mid]:
                if nums[left] <= k < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < k <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return False