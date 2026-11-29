# Bug review: no bugs found.
# - Iterating `for num in nums` while writing nums[k] is safe because k <= index of num,
#   so we only overwrite slots we have already read.
# - Empty list returns 0; all-equal-to-val returns 0; no-match returns len(nums).
# - Nit: `k` could be named `write_idx`.
class Solution:
    def removeElement(self, nums, val):
        k = 0
        for num in nums:
            if num != val:
                nums[k] = num
                k += 1
        return k