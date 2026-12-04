class Solution:
    """Length of the longest contiguous subarray with sum 0 (negatives allowed)."""

    def longest_zero_sum_brute(self, arr: list[int]) -> int:
        """O(n^2) time, O(1) extra space: try every start, extend the end."""
        longest = 0
        for start in range(len(arr)):
            running_sum = 0
            for end in range(start, len(arr)):
                running_sum += arr[end]
                if running_sum == 0:
                    longest = max(longest, end - start + 1)
        return longest

    def longest_zero_sum_optimized(self, arr: list[int]) -> int:
        """O(n) time, O(n) space: same prefix sum at two indices => zero-sum between them."""
        longest = 0
        prefix_sum = 0
        first_index: dict[int, int] = {0: -1}  # empty prefix ends before index 0

        for i, num in enumerate(arr):
            prefix_sum += num
            if prefix_sum in first_index:
                longest = max(longest, i - first_index[prefix_sum])
            else:  # keep earliest index -> longest length
                first_index[prefix_sum] = i
        return longest
