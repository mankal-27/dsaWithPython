class Solution:
    def max_product_brute(self, nums):
        """O(n^2) time, O(1) space. Try every start, extend the end."""
        if not nums:
            return 0
        best = nums[0]
        for start in range(len(nums)):
            product = 1
            for end in range(start, len(nums)):
                product *= nums[end]
                best = max(best, product)
        return best

    def max_product_optimized(self, nums):
        """Prefix/suffix scan: O(n) time, O(1) space."""
        if not nums:
            return 0
        n = len(nums)
        best = nums[0]
        prefix_product = 1
        suffix_product = 1
        for i in range(n):
            if prefix_product == 0:
                prefix_product = 1  # a zero breaks the subarray; restart
            if suffix_product == 0:
                suffix_product = 1
            prefix_product *= nums[i]
            suffix_product *= nums[n - 1 - i]
            best = max(best, prefix_product, suffix_product)
        return best


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([2, 3, -2, 4], 6),
        ([-2, 0, -1], 0),
        ([-2], -2),
        ([0], 0),
        ([-2, 3, -4], 24),
        ([0, -3], 0),
        ([-1, -2, -3], 6),
        ([2, -5, -2, -4, 3], 24),
        ([], 0),
    ]
    for arr, want in cases:
        for f in (s.max_product_brute, s.max_product_optimized):
            assert f(list(arr)) == want, (f.__name__, arr)
    print("all ok")
