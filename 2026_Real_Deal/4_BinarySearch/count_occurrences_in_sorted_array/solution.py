class Solution:
    def count_occurrences_brute(self, nums: list[int], x: int) -> int:
        count = 0
        for value in nums:
            if value == x:
                count += 1
        return count

    def count_occurrences_optimized(self, nums: list[int], x: int) -> int:
        first = self._find_first(nums, x)
        if first == -1:
            return 0
        return self._find_last(nums, x) - first + 1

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
