class Solution:
    def removeDuplicates(self, nums):
        firstIndex = 0
        for i in range(1, len(nums)):
            if nums[firstIndex] != nums[i]:
                # BUG: overwrites the last unique value at firstIndex with nums[i]; should increment first,
                # then write: firstIndex += 1; nums[firstIndex] = nums[i]
                nums[firstIndex] = nums[i]
                firstIndex += 1
        # BUG: with the fix above, return firstIndex + 1 is right; as written, the count is off for the array contents
        # (also returns 1 for an empty array, which should be 0)
        return firstIndex + 1
