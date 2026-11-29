class Solution:
    def rearrangeArray(self, nums):
        ans = [0] * len(nums)
        pos_index = 0
        neg_index = 1

        for num in nums:
            if num > 0 :
                ans[pos_index] = num
                pos_index += 2
            else:
                ans[neg_index] = num
                neg_index += 2
        return ans

    def rearrangeArray2(self, nums):
        pos = []
        neg = []

        for i in range(len(nums)):
            if nums[i] < 0 :
                neg.append(nums[i])
            else:
                # NOTE: 0 goes to pos here but to neg in rearrangeArray -> inconsistent (problem guarantees no zeros)
                pos.append(nums[i])

        for i in range(len(nums) // 2):
            nums[2 * i] = pos[i]
            # BUG: `nums(...)` is a call, not an index -> SyntaxError (can't assign to call). Use nums[2 * i + 1]
            nums(2 * i + 1) = neg[i]
        # NOTE: overwrites the caller's list in place (mutates input); return a new list instead
        return nums