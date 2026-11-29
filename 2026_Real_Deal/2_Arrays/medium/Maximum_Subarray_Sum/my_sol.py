class Solution:
    def maxSubArray(self, nums):
        # NOTE: empty input returns 0, which is ambiguous (0 is a valid sum).
        # LeetCode 53 guarantees n >= 1, so this is harmless there.
        if not nums:
            return 0

        max_sum = float('-inf')
        cur_sum = 0

        for x in nums:
            cur_sum += x

            # Correct: max is updated BEFORE the reset, so all-negative
            # arrays return the largest (least negative) element.
            if cur_sum > max_sum:
                max_sum = cur_sum
            if cur_sum < 0:
                cur_sum = 0
        return max_sum