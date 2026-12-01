class Solution:
    """Element with the second highest distinct frequency; ties -> smallest; none -> -1."""

    def second_most_frequent_brute(self, arr):
        """O(n^2) time, O(n) space."""
        if not arr:
            return -1
        counts = []
        for candidate in arr:
            c = 0
            for x in arr:
                if x == candidate:
                    c += 1
            counts.append(c)
        distinct = sorted(set(counts), reverse=True)
        if len(distinct) < 2:
            return -1
        target = distinct[1]
        return min(arr[i] for i in range(len(arr)) if counts[i] == target)

    def second_most_frequent_optimized(self, arr):
        """O(n) time, O(k) space."""
        if not arr:
            return -1
        freq = {}
        for x in arr:
            freq[x] = freq.get(x, 0) + 1

        max_freq = second_freq = 0
        for count in freq.values():
            if count > max_freq:
                second_freq, max_freq = max_freq, count
            elif count < max_freq and count > second_freq:
                second_freq = count
        if second_freq == 0:
            return -1

        best_elem = None
        for elem, count in freq.items():
            if count == second_freq and (best_elem is None or elem < best_elem):
                best_elem = elem
        return best_elem


if __name__ == "__main__":
    s = Solution()
    for arr, exp in (([1, 1, 1, 2, 2, 3], 2), ([1, 2, 2, 3, 3, 4], 1), ([4, 4, 5, 5], -1), ([], -1), ([7], -1)):
        assert s.second_most_frequent_brute(arr) == s.second_most_frequent_optimized(arr) == exp, arr
    print("ok")
