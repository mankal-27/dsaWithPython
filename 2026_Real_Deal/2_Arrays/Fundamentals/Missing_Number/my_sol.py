class Solution:
    def missingNumber(self, nums):
        n = len(nums)
        expectedSum = (n * (n + 1)) // 2
        actualSum = sum(nums)
        return expectedSum - actualSum
# Review: no bugs. Correct when nums holds n distinct values from 0..n (one missing).
# Note: this relies on that constraint; duplicates or out-of-range values give wrong answers.
# Fixed/restructured version with brute force + optimized: solution.py
