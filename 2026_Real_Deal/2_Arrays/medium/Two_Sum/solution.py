class Solution:
    def two_sum_brute(self, nums, target):
        """O(n^2) time, O(1) space. Try every pair."""
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []

    def two_sum_optimized(self, nums, target):
        """O(n) time, O(n) space. One pass with value -> index map."""
        seen = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in seen:
                return [seen[complement], index]
            seen[value] = index
        return []
