class Solution:
    def find_min_brute(self, nums: list[int]) -> int:
        lowest = nums[0]
        for value in nums:
            if value < lowest:
                lowest = value
        return lowest

    def find_min_optimized(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] > nums[right]:  # min is strictly right of mid
                left = mid + 1
            else:  # nums[mid] < nums[right]: mid itself could be the min
                right = mid
        return nums[left]
