class Solution:
    def getFloorAndCeil(self, nums, x):
        # BUG: both helpers below declare `self` as first param, but they are plain
        # nested functions called as find_floor(nums, x) -> TypeError (missing arg).
        # Fix: drop `self` from both helpers. The binary-search logic itself is correct.
        def find_floor(self, arr:list[int], target:int) -> int:
            left, right = 0, len(arr) - 1
            ans = -1

            while(left <= right):
                mid = left + (right - left) // 2

                if(arr[mid] <= target):
                    ans = arr[mid]
                    left = mid + 1
                else:
                    right = mid - 1
            return ans

        def find_ceil(self, arr:list[int], target:int) -> int:
            left, right = 0, len(arr) - 1
            ans = -1

            while(left <= right):
                mid = left + (right - left) // 2

                if arr[mid] >= target:
                    ans = arr[mid]
                    right = mid - 1
                else:
                    left = mid + 1
            return ans

        return find_floor(nums, x), find_ceil(nums, x)