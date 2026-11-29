class Solution:
    def sort_brute(self, nums):
        """O(n) time, O(1) space. Count each value, then overwrite in place."""
        zeros = ones = twos = 0
        for value in nums:
            if value == 0:
                zeros += 1
            elif value == 1:
                ones += 1
            else:
                twos += 1

        nums[:zeros] = [0] * zeros
        nums[zeros:zeros + ones] = [1] * ones
        nums[zeros + ones:] = [2] * twos
        return nums

    def sort_optimized(self, nums):
        """O(n) time, O(1) space. Dutch National Flag, single pass."""
        low, mid, high = 0, 0, len(nums) - 1

        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1  # do not advance mid: swapped-in value is unchecked
        return nums


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([2, 0, 2, 1, 1, 0], [0, 0, 1, 1, 2, 2]),
        ([2, 0, 1], [0, 1, 2]),
        ([0], [0]),
        ([], []),
        ([1, 1, 1], [1, 1, 1]),
        ([2, 2, 1, 1, 0, 0], [0, 0, 1, 1, 2, 2]),
    ]
    for arr, want in cases:
        for f in (s.sort_brute, s.sort_optimized):
            assert f(list(arr)) == want, (f.__name__, arr)
    print("all ok")
