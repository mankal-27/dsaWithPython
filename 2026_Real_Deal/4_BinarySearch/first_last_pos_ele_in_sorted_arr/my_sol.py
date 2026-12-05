class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def lower_bound(x: int) -> int:
            low = 0
            high = len(nums) - 1
            ans = len(nums)

            while low <= high:
                mid = low + (high - low) // 2
                if nums[mid] >= x:
                    ans = mid
                    high = mid - 1
                else:
                    low = mid + 1
            return ans

        def upper_bound(x: int) -> int:
            low = 0
            high = len(nums) - 1
            ans = len(nums)

            # BUG: should be `low <= high`. With `<` the last single-element
            # window is never checked, e.g. nums=[2,2,3], target=2 -> returns
            # upper_bound=3 (should be 2), so last=2 instead of 1.
            while low < high:
                mid = low + (high - low) // 2
                if nums[mid] > x:
                    ans = mid
                    high = mid - 1
                else:
                    low = mid + 1
            return ans

        first = lower_bound(target)
        if first == len(nums) or nums[first] != target:
            return [-1, -1]

        last = upper_bound(target) - 1
        return [first, last]