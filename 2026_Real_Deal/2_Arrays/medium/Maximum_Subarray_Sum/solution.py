class Solution:
    def max_subarray_brute(self, nums):
        """O(n^2) time, O(1) space. Try every start, extend the end."""
        if not nums:
            return 0
        best = float('-inf')
        for start in range(len(nums)):
            running = 0
            for end in range(start, len(nums)):
                running += nums[end]
                best = max(best, running)
        return best

    def max_subarray_optimized(self, nums):
        """Kadane's algorithm: O(n) time, O(1) space."""
        if not nums:
            return 0
        best = float('-inf')
        running = 0
        for value in nums:
            running += value
            best = max(best, running)
            if running < 0:
                running = 0  # a negative prefix only hurts; drop it
        return best


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ([1], 1),
        ([5, 4, -1, 7, 8], 23),
        ([-3, -1, -2], -1),
        ([0, 0, 0], 0),
        ([], 0),
    ]
    for arr, want in cases:
        for f in (s.max_subarray_brute, s.max_subarray_optimized):
            assert f(list(arr)) == want, (f.__name__, arr)
    print("all ok")
