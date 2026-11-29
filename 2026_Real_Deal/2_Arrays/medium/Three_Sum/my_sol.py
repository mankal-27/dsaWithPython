class Solution:
    def threeSum(self, nums):
        # BUG 3: nums.sort() mutates the caller's list (minor).
        nums.sort()
        ans = []

        for i, a in enumerate(nums):
            if a > 0:
                break
            if i > 0 and a == nums[i - 1]:
                continue

            # BUG 1: no `while left < right:` loop below, so each i does only ONE
            # pointer move and most triplets are missed (e.g. [-1,0,1,2,-1,-4]).
            left = i + 1
            right = len(nums) - 1

            while left < right:

                total = a + nums[left] + nums[right]

                if total > 0 :
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    ans.append([a, nums[left], nums[right]])
                    left += 1
                    right -= 1

                    # BUG 2: only reached once because of missing loop; also nums[left]
                    # skip is right, but needs to run inside the while loop.
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return ans