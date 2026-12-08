class Solution:
    def countOccurances(self, arr, target):
        # BUG 1: nested function is not a method, so `self` becomes a required arg;
        # first_post(arr, target) below raises TypeError. Drop `self`.
        def first_post(self, nums, x):
            low, high = 0, len(nums) - 1
            first = -1

            while low <= high:
                mid = low + (high - low) // 2

                if nums[mid] == x:
                    first = mid
                    high = mid - 1
                elif nums[mid] < x:
                    low = mid + 1
                else:
                    high = mid - 1
            return first

        # BUG 1 (same): drop `self` here too.
        def last_pos(self, nums, x):
            low, high = 0, len(nums) - 1
            last = -1

            while low <= high:
                mid = low + (high - low) // 2

                if nums[mid] == x:
                    last = mid
                    low = mid + 1
                elif nums[mid] < x:
                    low = mid + 1
                else:
                    high = mid - 1
            return last
        first = first_post(arr, target)
        if first == -1:
            return 0
        last = last_pos(arr, target)
        return last - first + 1