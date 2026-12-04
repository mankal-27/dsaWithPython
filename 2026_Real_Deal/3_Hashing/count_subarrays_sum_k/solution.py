from typing import List


class Solution:
    def count_subarrays_brute(self, nums: List[int], k: int) -> int:
        """O(n^2) time, O(1) space."""
        total = 0
        for start in range(len(nums)):
            running_sum = 0
            for end in range(start, len(nums)):
                running_sum += nums[end]
                if running_sum == k:
                    total += 1
        return total

    def count_subarrays_optimized(self, nums: List[int], k: int) -> int:
        """O(n) time, O(n) space: prefix sum + frequency map."""
        prefix_freq = {0: 1}  # empty prefix
        prefix_sum = 0
        total = 0
        for num in nums:
            prefix_sum += num
            total += prefix_freq.get(prefix_sum - k, 0)
            prefix_freq[prefix_sum] = prefix_freq.get(prefix_sum, 0) + 1
        return total
