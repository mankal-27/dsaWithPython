class Solution:
    def twoSum(self, nums, target):
        hashmap = {}
        for i , num in enumerate(nums):
            complement = target - num
            if complement in hashmap:
                # BUG: hashmap[complement, i] looks up the tuple key (complement, i) -> KeyError.
                # Fix: return [hashmap[complement], i]
                return [hashmap[complement], i]
            hashmap[num] = i
        return []