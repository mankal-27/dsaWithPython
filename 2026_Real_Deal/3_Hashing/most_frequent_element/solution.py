class Solution:
    """Most frequent element; on a tie return the smallest value. Empty -> None."""

    def most_frequent_brute(self, nums):
        """O(n^2) time, O(1) space: count each element by scanning the list."""
        if not nums:
            return None
        best_elem, best_count = None, 0
        for candidate in nums:
            count = 0
            for x in nums:
                if x == candidate:
                    count += 1
            if count > best_count or (count == best_count and candidate < best_elem):
                best_elem, best_count = candidate, count
        return best_elem

    def most_frequent_optimized(self, nums):
        """O(n) time, O(k) space: hash map of counts, then one pass over it."""
        if not nums:
            return None
        freq = {}
        for x in nums:
            freq[x] = freq.get(x, 0) + 1

        best_elem, best_count = None, 0
        for elem, count in freq.items():
            if count > best_count or (count == best_count and elem < best_elem):
                best_elem, best_count = elem, count
        return best_elem


if __name__ == "__main__":
    s = Solution()
    for arr in ([1, 3, 2, 3, 1], [5], [], [4, 4, 2, 2, 9], [-1, -1, 3, 3]):
        assert s.most_frequent_brute(arr) == s.most_frequent_optimized(arr)
        print(arr, "->", s.most_frequent_optimized(arr))
