class Solution:
    def leaders_brute(self, nums):
        """O(n^2) time, O(1) extra space. Compare each element with all on its right."""
        leaders = []
        n = len(nums)
        for i in range(n):
            is_leader = True
            for j in range(i + 1, n):
                if nums[j] >= nums[i]:
                    is_leader = False
                    break
            if is_leader:
                leaders.append(nums[i])
        return leaders

    def leaders_optimized(self, nums):
        """O(n) time, O(1) extra space. Scan right to left tracking the max."""
        if not nums:
            return []
        leaders = [nums[-1]]
        max_from_right = nums[-1]
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] > max_from_right:
                max_from_right = nums[i]
                leaders.append(nums[i])
        leaders.reverse()
        return leaders
