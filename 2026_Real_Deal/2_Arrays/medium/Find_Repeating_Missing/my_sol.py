class Solution:
    def findMissingRepeatingNumber(self, nums):
        n = len(nums)

        expected_sum = n * (n + 1) // 2
        expected_sq_sum = n * (n + 1) * (2 * n + 1) // 6

        actual_sum = sum(nums)
        actual_sq_sum = sum(x*x for x in nums)

        # BUG-REVIEW: diff = repeating - missing. Never 0 when the input is valid
        # (exactly one repeat + one missing); on invalid input the // below raises ZeroDivisionError.
        diff = actual_sum - expected_sum
        total_ab = (actual_sq_sum - expected_sq_sum) // diff

        # a+b = (sq_diff)/(a-b) -> solve the pair of equations: a-b=diff, a+b=total_ab
        repeating = (diff + total_ab) // 2
        missing = repeating - diff
        return [repeating, missing]