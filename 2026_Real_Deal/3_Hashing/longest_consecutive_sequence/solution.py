class Solution:
    """Length of the longest run of consecutive integers (any order, duplicates allowed)."""

    def longest_consecutive_brute(self, nums):
        """O(n^3) worst case time (list membership is O(n)), O(1) extra space."""
        longest = 0
        for start in nums:
            length = 1
            while (start + length) in nums:  # linear scan of the list
                length += 1
            longest = max(longest, length)
        return longest

    def longest_consecutive_sorting(self, nums):
        """O(n log n) time, O(n) space."""
        if not nums:
            return 0
        ordered = sorted(set(nums))
        longest = current = 1
        for i in range(1, len(ordered)):
            if ordered[i] == ordered[i - 1] + 1:
                current += 1
            else:
                current = 1
            longest = max(longest, current)
        return longest

    def longest_consecutive_optimized(self, nums):
        """O(n) time, O(n) space: only start counting at sequence starts."""
        values = set(nums)
        longest = 0
        for value in values:
            if value - 1 not in values:  # value begins a sequence
                end = value
                while end + 1 in values:
                    end += 1
                longest = max(longest, end - value + 1)
        return longest
