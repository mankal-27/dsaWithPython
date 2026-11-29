class Solution:
    def leaders(self, nums):
        if not nums:
            return []
        leader = []
        max_from_right = nums[-1]
        leader.append(max_from_right)

        for i in range(len(nums) - 2, -1, -1):
            if nums[i] > max_from_right:
                max_from_right = nums[i]
                leader.append(nums[i])

        leader.reverse()
        return leader