class Solution:
    def maxProduct(self, nums):
        n = len(nums)
        ans = float('-inf')
        prefix = 1
        suffix = 1

        for i in range(n):
            if prefix == 0:
                prefix = 1
            if suffix == 0:
                suffix = 1

            prefix *= nums[i]
            suffix *= nums[n - i - 1]
            ans = max(ans, prefix, suffix)
        return int(ans)

# BUG REVIEW (upcode):
# - Core logic is correct: resetting a 0 prefix/suffix to 1 restarts the product,
#   and the max of prefix and suffix scans covers every subarray (zeros, odd negatives).
# - Minor: empty list -> int(float('-inf')) raises OverflowError. Guard with `if not nums`.
# - Minor: `int(ans)` is only needed because ans starts as float('-inf'); start with nums[0] instead.
