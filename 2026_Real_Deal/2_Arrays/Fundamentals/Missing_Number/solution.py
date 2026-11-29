class Solution:
    def missingNumberBruteForce(self, nums):
        """Check every value 0..n for membership using a set. O(n) time, O(n) space."""
        seen = set(nums)
        for candidate in range(len(nums) + 1):
            if candidate not in seen:
                return candidate
        return -1

    def missingNumberOptimized(self, nums):
        """Expected sum 0..n minus actual sum. O(n) time, O(1) space."""
        n = len(nums)
        expected_sum = n * (n + 1) // 2
        return expected_sum - sum(nums)

    def missingNumberXor(self, nums):
        """XOR all indices 0..n with all values; pairs cancel. O(n) time, O(1) space."""
        result = len(nums)
        for i, value in enumerate(nums):
            result ^= i ^ value
        return result
