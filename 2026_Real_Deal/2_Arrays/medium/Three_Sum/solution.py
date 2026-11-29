class Solution:
    def threeSumBrute(self, nums):
        """O(n^3) time, O(k) space: try every triple, dedupe via set of sorted tuples."""
        n = len(nums)
        found = set()
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    if nums[i] + nums[j] + nums[k] == 0:
                        found.add(tuple(sorted((nums[i], nums[j], nums[k]))))
        return [list(t) for t in found]

    def threeSumOptimized(self, nums):
        """O(n^2) time, O(1) extra space: sort + fix one value + two pointers."""
        sorted_nums = sorted(nums)  # don't mutate caller's list
        n = len(sorted_nums)
        result = []

        for i in range(n - 2):
            fixed = sorted_nums[i]
            if fixed > 0:
                break
            if i > 0 and fixed == sorted_nums[i - 1]:
                continue

            left, right = i + 1, n - 1
            while left < right:
                total = fixed + sorted_nums[left] + sorted_nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([fixed, sorted_nums[left], sorted_nums[right]])
                    left += 1
                    right -= 1
                    while left < right and sorted_nums[left] == sorted_nums[left - 1]:
                        left += 1
                    while left < right and sorted_nums[right] == sorted_nums[right + 1]:
                        right -= 1
        return result

    threeSum = threeSumOptimized
