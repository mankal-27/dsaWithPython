class Solution:
    def get_floor_and_ceil_brute(self, nums: list[int], x: int) -> tuple[int, int]:
        floor_value, ceil_value = -1, -1
        for value in nums:
            if value <= x:
                floor_value = value  # sorted, so the last value <= x wins
            if value >= x and ceil_value == -1:
                ceil_value = value  # first value >= x wins
        return floor_value, ceil_value

    def get_floor_and_ceil_optimized(self, nums: list[int], x: int) -> tuple[int, int]:
        return self._find_floor(nums, x), self._find_ceil(nums, x)

    def _find_floor(self, nums: list[int], x: int) -> int:
        left, right = 0, len(nums) - 1
        floor_value = -1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] <= x:
                floor_value = nums[mid]
                left = mid + 1
            else:
                right = mid - 1
        return floor_value

    def _find_ceil(self, nums: list[int], x: int) -> int:
        left, right = 0, len(nums) - 1
        ceil_value = -1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] >= x:
                ceil_value = nums[mid]
                right = mid - 1
            else:
                left = mid + 1
        return ceil_value
