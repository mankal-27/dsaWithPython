class Solution:
    def find_brute(self, nums):
        """O(n^2) time, O(1) space. Count every value 1..n. Returns [repeating, missing]."""
        n = len(nums)
        repeating = missing = -1
        for value in range(1, n + 1):
            count = nums.count(value)
            if count == 2:
                repeating = value
            elif count == 0:
                missing = value
        return [repeating, missing]

    def find_hashmap(self, nums):
        """O(n) time, O(n) space. Frequency array."""
        n = len(nums)
        freq = [0] * (n + 1)
        for value in nums:
            freq[value] += 1
        repeating = missing = -1
        for value in range(1, n + 1):
            if freq[value] == 2:
                repeating = value
            elif freq[value] == 0:
                missing = value
        return [repeating, missing]

    def find_optimized(self, nums):
        """O(n) time, O(1) space. Sum and sum-of-squares equations."""
        n = len(nums)
        diff = sum(nums) - n * (n + 1) // 2                      # a - b
        sq_diff = sum(x * x for x in nums) - n * (n + 1) * (2 * n + 1) // 6  # a^2 - b^2
        total = sq_diff // diff                                  # a + b
        repeating = (diff + total) // 2
        missing = repeating - diff
        return [repeating, missing]


if __name__ == "__main__":
    s = Solution()
    for arr, want in [([3, 1, 2, 5, 3], [3, 4]), ([1, 1], [1, 2]), ([2, 2], [2, 1]),
                      ([4, 3, 6, 2, 1, 1], [1, 5])]:
        for f in (s.find_brute, s.find_hashmap, s.find_optimized):
            assert f(list(arr)) == want, (f.__name__, arr)
    print("all ok")
