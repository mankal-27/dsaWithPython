class Solution:
    def search_range_brute(self, nums: list[int], x: int) -> tuple[int, int]:
        first, last = -1, -1
        for i, value in enumerate(nums):
            if value == x:
                if first == -1:
                    first = i
                last = i
        return first, last

    def search_range_optimized(self, nums: list[int], x: int) -> tuple[int, int]:
        first = self._find_first(nums, x)
        if first == -1:
            return -1, -1
        return first, self._find_last(nums, x)

    def _find_first(self, nums: list[int], x: int) -> int:
        left, right = 0, len(nums) - 1
        first_index = -1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == x:
                first_index = mid
                right = mid - 1  # keep looking further left
            elif nums[mid] < x:
                left = mid + 1
            else:
                right = mid - 1
        return first_index

    def _find_last(self, nums: list[int], x: int) -> int:
        left, right = 0, len(nums) - 1
        last_index = -1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == x:
                last_index = mid
                left = mid + 1  # keep looking further right
            elif nums[mid] < x:
                left = mid + 1
            else:
                right = mid - 1
        return last_index
