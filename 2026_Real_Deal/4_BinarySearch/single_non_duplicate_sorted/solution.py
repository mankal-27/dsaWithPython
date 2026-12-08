class Solution:
    def single_non_duplicate_brute(self, nums: list[int]) -> int:
        # Pairs sit at (0,1), (2,3), ...; first pair that breaks reveals the single.
        for i in range(0, len(nums) - 1, 2):
            if nums[i] != nums[i + 1]:
                return nums[i]
        return nums[-1] if nums else -1

    def single_non_duplicate_optimized(self, nums: list[int]) -> int:
        if not nums:
            return -1
        left, right = 0, len(nums) - 1
        while left < right:
            mid = left + (right - left) // 2
            if mid % 2 == 1:
                mid -= 1  # always compare from the even index of a pair
            if nums[mid] == nums[mid + 1]:
                left = mid + 2  # pairs intact so far, single is to the right
            else:
                right = mid  # pair broken, single is at mid or to its left
        return nums[left]
