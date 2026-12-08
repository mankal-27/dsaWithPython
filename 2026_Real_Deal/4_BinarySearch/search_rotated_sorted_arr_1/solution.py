class Solution:
    def search_brute(self, nums: list[int], k: int) -> int:
        for index, value in enumerate(nums):
            if value == k:
                return index
        return -1

    def search_optimized(self, nums: list[int], k: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == k:
                return mid

            if nums[left] <= nums[mid]:  # left half [left..mid] is sorted
                if nums[left] <= k < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:  # right half [mid..right] is sorted
                if nums[mid] < k <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1
