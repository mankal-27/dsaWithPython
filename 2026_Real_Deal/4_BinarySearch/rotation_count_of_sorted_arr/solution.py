class Solution:
    def find_rotation_count_brute(self, nums: list[int]) -> int:
        min_idx = 0
        for idx, value in enumerate(nums):
            if value < nums[min_idx]:
                min_idx = idx
        return min_idx

    def find_rotation_count_optimized(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] > nums[right]:  # min is strictly right of mid
                left = mid + 1
            else:  # mid itself could be the min
                right = mid
        return left
