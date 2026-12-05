class Solution:
    def search(self, nums, target):
        left = 0
        right = len(nums) - 1

        while(left <= right):
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1

# Bug review: no bugs found.
# - mid = left + (right - left) // 2 avoids overflow; loop `left <= right` covers the single-element case.
# - Moves are mid+1 / mid-1, so the window always shrinks (no infinite loop).
# - Empty array: right = -1, loop skipped, returns -1.
