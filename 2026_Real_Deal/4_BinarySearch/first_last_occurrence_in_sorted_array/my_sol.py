class Solution:
    def searchRange(self, nums: list[int], x: int) -> tuple[int, int]:


        # BUG 1: nested function is not a method, so `self` becomes a required arg -> TypeError on call
        def _find_first(self, nums: list[int], x: int) -> int:
            left, right = 0, len(nums) - 1
            ans = -1

            while left <= right:
                mid = left + (right - left) // 2

                if nums[mid] == x:
                    ans = mid
                    right = mid - 1
                elif nums[mid] < x:
                    left = mid + 1
                else:
                    right = mid - 1
            return ans

        # BUG 1 (same): remove `self` here too
        def _find_last(self, nums: list[int], x: int) -> int:
            left, right = 0, len(nums) - 1
            ans = -1

            while left <= right:
                mid = left + (right - left) // 2

                if nums[mid] == x:
                    ans = mid 
                    left = left + 1  # BUG 2: should be `left = mid + 1`; this crawls one step at a time -> O(n) on e.g. [2,2,2,2], x=2
                elif nums[mid] < x:
                    left = mid + 1
                else:
                    right = mid - 1
            return ans
        first = _find_first(nums, x)

        if first == -1:
            return [-1, -1]
        last = _find_last(nums, x)
        return [first, last]  # BUG 3: annotation says tuple but a list is returned