class Solution:
    def removeDuplicatesBruteForce(self, nums):
        """Collect unique values in order with a set, copy back. O(n) time, O(n) space."""
        seen = set()
        unique_values = []
        for value in nums:
            if value not in seen:
                seen.add(value)
                unique_values.append(value)
        for i, value in enumerate(unique_values):
            nums[i] = value
        return len(unique_values)

    def removeDuplicatesOptimized(self, nums):
        """Two pointers: last_unique_index marks the last unique value; write each new value after it. O(n) time, O(1) space."""
        if not nums:
            return 0
        firstIndex = 0
        for i in range(1, len(nums)):
            if nums[firstIndex] != nums[i]:
                firstIndex += 1
                nums[firstIndex] = nums[i]
        return firstIndex + 1
