class Solution:
    def upperBoundBruteForce(self, nums, x):
        for index, value in enumerate(nums):
            if value > x:
                return index
        return len(nums)

    def upperBoundOptimized(self, nums, x):
        n = len(nums)
        low = 0
        high = len(nums) - 1
        ans = n

        while(low <= high):
            mid = low + (high - low) // 2

            if(nums[mid] > x):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans