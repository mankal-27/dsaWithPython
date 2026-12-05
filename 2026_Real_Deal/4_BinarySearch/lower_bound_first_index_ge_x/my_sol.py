class Solution:
    def lowerBoundBruteForce(self, nums, x):
        n = len(nums)
        for i in range(n):
            if nums[i] >= x:
                return i
        return n

    def lowerBoundOptimized(self, nums, x):
        n = len(nums)
        low = 0
        high = len(nums) - 1
        ans = n

        # BUG: should be `low <= high`. With `<`, a window of one element is never checked,
        # e.g. nums=[5], x=3 returns 1 (expected 0); nums=[1,3], x=3 returns 2 (expected 1).
        while(low < high):
            mid = low + (high - low) // 2
            if nums[mid] >= x:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return ans