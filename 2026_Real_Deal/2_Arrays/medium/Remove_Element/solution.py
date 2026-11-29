class Solution:
    def remove_element_brute(self, nums, val):
        """O(n) time, O(n) extra space. Copy kept values to a new list, write back."""
        kept = [num for num in nums if num != val]
        for i, num in enumerate(kept):
            nums[i] = num
        return len(kept)

    def remove_element_optimized(self, nums, val):
        """O(n) time, O(1) extra space. Two pointers: write_idx marks next slot to keep."""
        write_idx = 0
        for read_idx in range(len(nums)):
            if nums[read_idx] != val:
                nums[write_idx] = nums[read_idx]
                write_idx += 1
        return write_idx
