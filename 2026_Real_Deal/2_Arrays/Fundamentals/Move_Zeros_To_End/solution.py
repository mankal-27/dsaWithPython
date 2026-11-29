class Solution:
    def moveZeroToEndBruteForce(self, nums):
        """Collect non-zeros in a temp list, copy back, pad with zeros. O(n) time, O(n) space."""
        non_zeros = [value for value in nums if value != 0]
        for i, value in enumerate(non_zeros):
            nums[i] = value
        for i in range(len(non_zeros), len(nums)):
            nums[i] = 0
        return nums

    def moveZeroToEndOptimized(self, nums):
        """Write non-zeros forward with one pointer, then fill the tail with zeros. O(n) time, O(1) space."""
        insert_pos = 0
        for value in nums:
            if value != 0:
                nums[insert_pos] = value
                insert_pos += 1
        for i in range(insert_pos, len(nums)):
            nums[i] = 0
        return nums
