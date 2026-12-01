class Solution:
    """Sum of the highest and the lowest element frequency; empty array -> 0."""

    def sum_high_low_freq_brute(self, arr: list[int]) -> int:
        """O(n^2) time, O(1) extra space: count every element by scanning the array."""
        if not arr:
            return 0
        highest = 0
        lowest = len(arr)
        for candidate in arr:
            count = 0
            for x in arr:
                if x == candidate:
                    count += 1
            highest = max(highest, count)
            lowest = min(lowest, count)
        return highest + lowest

    def sum_high_low_freq_optimized(self, arr: list[int]) -> int:
        """O(n) time, O(k) space (k = distinct values): hash map of value -> count."""
        if not arr:
            return 0
        freq: dict[int, int] = {}
        for x in arr:
            freq[x] = freq.get(x, 0) + 1

        highest = 0
        lowest = len(arr)
        for count in freq.values():
            highest = max(highest, count)
            lowest = min(lowest, count)
        return highest + lowest


if __name__ == "__main__":
    s = Solution()
    cases = (
        ([1, 2, 2, 3, 3, 3], 4),
        ([5, 5, 5], 6),
        ([1, 2, 3], 2),
        ([7], 2),
        ([], 0),
        ([1, 1, 2, 2], 4),
    )
    for arr, exp in cases:
        assert s.sum_high_low_freq_brute(arr) == s.sum_high_low_freq_optimized(arr) == exp, arr
    print("ok")
