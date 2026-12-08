class Solution:
    def findKRotationBruteForce(self, nums):
        min_val = float("inf")
        min_idx = 0

        for i, val in enumerate(nums):
            if val < min_val:
                min_val = val
                min_idx = i
        return min_idx

    def findKRotationOptimized(self, nums):
        left, right = 0, len(nums) - 1
        min_val = float("inf")
        min_idx = 0

        while left <= right:
            mid = left + (right - left) // 2

            # BUG (duplicates only): [2,2,2,0,2] -> 2 <= 2 returns idx 0, not 3
            if nums[left] <= nums[right]:
                if nums[left] < min_val:
                    min_val = nums[left]
                    min_idx = left
                break

            if nums[left] <= nums[mid]:
                if nums[left] < min_val:
                    min_val = nums[left]
                    min_idx = left
                left = mid + 1
            else:
                if nums[mid] < min_val:
                    min_val = nums[mid]
                    min_idx = mid
                right = mid - 1
        return min_idx