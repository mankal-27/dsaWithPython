from typing import List


class Solution:
    def count_subarrays_brute(self, nums: List[int], k: int) -> int:
        """O(n^2) time, O(1) space."""
        total = 0
        for start in range(len(nums)):
            running_xor = 0
            for end in range(start, len(nums)):
                running_xor ^= nums[end]
                if running_xor == k:
                    total += 1
        return total

    def count_subarrays_optimized(self, nums: List[int], k: int) -> int:
        """O(n) time, O(n) space: prefix xor + frequency map."""
        prefix_freq = {0: 1}  # empty prefix
        prefix_xor = 0
        total = 0
        for num in nums:
            prefix_xor ^= num
            total += prefix_freq.get(prefix_xor ^ k, 0)
            prefix_freq[prefix_xor] = prefix_freq.get(prefix_xor, 0) + 1
        return total
