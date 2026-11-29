class Solution:
    def majority_brute(self, nums):
        """O(n^2) time, O(1) extra space. Count every distinct value."""
        threshold = len(nums) // 3
        result = []
        for value in nums:
            if value not in result and nums.count(value) > threshold:
                result.append(value)
        return result

    def majority_hashmap(self, nums):
        """O(n) time, O(n) space."""
        threshold = len(nums) // 3
        counts = {}
        for value in nums:
            counts[value] = counts.get(value, 0) + 1
        return [value for value, c in counts.items() if c > threshold]

    def majority_optimized(self, nums):
        """Extended Boyer-Moore voting: O(n) time, O(1) space."""
        candidate1 = candidate2 = None
        count1 = count2 = 0

        for value in nums:
            if value == candidate1:
                count1 += 1
            elif value == candidate2:
                count2 += 1
            elif count1 == 0:
                candidate1, count1 = value, 1
            elif count2 == 0:
                candidate2, count2 = value, 1
            else:
                count1 -= 1
                count2 -= 1

        threshold = len(nums) // 3
        result = []
        for candidate in (candidate1, candidate2):
            if candidate is not None and nums.count(candidate) > threshold:
                result.append(candidate)
        return sorted(result)


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([3, 2, 3], [3]),
        ([1], [1]),
        ([1, 2], [1, 2]),
        ([1, 1, 1, 3, 3, 2, 2, 2], [1, 2]),
        ([1, 2, 3, 4], []),
        ([], []),
        ([2, 2, 2, 2], [2]),
    ]
    for arr, want in cases:
        for f in (s.majority_brute, s.majority_hashmap, s.majority_optimized):
            assert sorted(f(list(arr))) == want, (f.__name__, arr)
    print("all ok")
