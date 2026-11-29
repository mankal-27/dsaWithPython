class Solution:
    def majority_brute(self, nums):
        """O(n^2) time, O(1) space. Count every element."""
        n = len(nums)
        for value in nums:
            if nums.count(value) > n // 2:
                return value
        return -1

    def majority_hashmap(self, nums):
        """O(n) time, O(n) space."""
        counts = {}
        for value in nums:
            counts[value] = counts.get(value, 0) + 1
            if counts[value] > len(nums) // 2:
                return value
        return -1

    def majority_sorted(self, nums):
        """O(n log n) time. Sorts a copy, then verifies the middle."""
        if not nums:
            return -1
        candidate = sorted(nums)[len(nums) // 2]
        return candidate if nums.count(candidate) > len(nums) // 2 else -1

    def majority_optimized(self, nums):
        """Boyer-Moore voting: O(n) time, O(1) space."""
        candidate, count = None, 0
        for value in nums:
            if count == 0:
                candidate, count = value, 1
            elif value == candidate:
                count += 1
            else:
                count -= 1
        if nums and nums.count(candidate) > len(nums) // 2:
            return candidate
        return -1


if __name__ == "__main__":
    s = Solution()
    for arr, want in [([3, 2, 3], 3), ([2, 2, 1, 1, 1, 2, 2], 2), ([1, 2, 3], -1), ([], -1), ([5], 5)]:
        for f in (s.majority_brute, s.majority_hashmap, s.majority_sorted, s.majority_optimized):
            assert f(list(arr)) == want, (f.__name__, arr)
    print("all ok")
