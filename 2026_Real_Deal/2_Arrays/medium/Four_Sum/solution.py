class Solution:
    def fourSumBrute(self, nums, target):
        """O(n^4) time, O(k) space: try every quadruple, dedupe via set of sorted tuples."""
        n = len(nums)
        found = set()
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    for m in range(k + 1, n):
                        if nums[i] + nums[j] + nums[k] + nums[m] == target:
                            found.add(tuple(sorted((nums[i], nums[j], nums[k], nums[m]))))
        return [list(t) for t in found]

    def fourSumOptimized(self, nums, target):
        """O(n^3) time, O(1) extra space: sort + fix two values + two pointers."""
        sorted_nums = sorted(nums)  # don't mutate caller's list
        n = len(sorted_nums)
        result = []

        for i in range(n - 3):
            if i > 0 and sorted_nums[i] == sorted_nums[i - 1]:
                continue
            for j in range(i + 1, n - 2):
                if j > i + 1 and sorted_nums[j] == sorted_nums[j - 1]:
                    continue

                left, right = j + 1, n - 1
                while left < right:
                    total = sorted_nums[i] + sorted_nums[j] + sorted_nums[left] + sorted_nums[right]
                    if total < target:
                        left += 1
                    elif total > target:
                        right -= 1
                    else:
                        result.append([sorted_nums[i], sorted_nums[j], sorted_nums[left], sorted_nums[right]])
                        left += 1
                        right -= 1
                        while left < right and sorted_nums[left] == sorted_nums[left - 1]:
                            left += 1
                        while left < right and sorted_nums[right] == sorted_nums[right + 1]:
                            right -= 1
        return result

    fourSum = fourSumOptimized
