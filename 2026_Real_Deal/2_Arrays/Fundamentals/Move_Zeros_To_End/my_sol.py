class Solution:
    def moveZeroToEndBruteForce(self, nums):
        temp = []
        for num in nums:
            if num != 0:
                temp.append(num)
        for i in range(len(temp)):
            nums[i] = temp[i]  
        for i in range(len(temp), len(nums)):
            nums[i] = 0

    def moveZeroToEndOptimize(self, nums):
        insert_pos = 0
        for num in nums:
            if num != 0:
                nums[insert_pos] = num
                insert_pos += 1
        while insert_pos < len(nums):
            nums[insert_pos] = 0
            insert_pos += 1
