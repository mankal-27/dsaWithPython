class Solution:
    def majorityElement(self, nums):
        candidate = None
        count = 0

        for num in nums:
            if count == 0:
                candidate = num
                count = 1
            elif num == candidate:
                count += 1
            else:
                count -= 1

        if nums.count(candidate) > len(nums) // 2:
            return candidate

        return -1

    def majorityElement1(self, nums):
        # BUG: nums.sort() mutates the caller's list; O(n log n).
        # BUG: no verification -> wrong if no majority; IndexError on [].
        nums.sort()
        n = len(nums)
        return nums[n // 2]
    