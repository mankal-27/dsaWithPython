class Solution:
    def majorityElementTwo(self, nums):
        if not nums:
            return []
        cand1 = cand2 = None
        cnt1 = cnt2 = 0

        for x in nums:
            if x == cand1:
                cnt1 += 1
            elif x == cand2:
                cnt2 += 1
            elif cnt1 == 0:
                cand1 = x
                cnt1 += 1
            elif cnt2 == 0:
                cand2 = x
                cnt2 += 1
            else:
                cnt1 -= 1
                cnt2 -= 1

       
        threshold = len(nums) // 3
        result = []

        # NOTE: iterating a set gives no guaranteed order; return sorted(result) if order matters.
        for c in {cand1, cand2}:
            if c is not None and nums.count(c) > threshold:
                result.append(c)
        return result