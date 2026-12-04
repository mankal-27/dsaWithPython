class Solution:
    """Length of the longest contiguous subarray whose sum equals k (negatives allowed)."""

    def longest_subarray_brute(self, nums: list[int], k: int) -> int:
        """O(n^2) time, O(1) extra space: try every start, extend the end."""
        longest = 0
        for start in range(len(nums)):
            running_sum = 0
            for end in range(start, len(nums)):
                running_sum += nums[end]
                if running_sum == k:
                    longest = max(longest, end - start + 1)
        return longest

    def longest_subarray_optimized(self, nums: list[int], k: int) -> int:
        """O(n) time, O(n) space: prefix sums + first index where each prefix appeared."""
        longest = 0
        prefix_sum = 0
        first_index: dict[int, int] = {0: -1}  # empty prefix ends before index 0

        for i, num in enumerate(nums):
            prefix_sum += num
            needed = prefix_sum - k
            if needed in first_index:
                longest = max(longest, i - first_index[needed])
            if prefix_sum not in first_index:  # keep earliest index -> longest length
                first_index[prefix_sum] = i
        return longest
