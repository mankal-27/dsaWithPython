# Bug review: no correctness bugs found. Dedupe on i, j, left, right is correct; input is not mutated (sorted copy).
# Minor: no early pruning (e.g. break when 4*sorted_nums[i] > target for non-negatives) - optional speed-up only.
class Solution:
    def fourSum(self, nums, target):
        sorted_nums = sorted(nums)
        n = len(sorted_nums)
        ans = []

        for i in range(n - 3):
            if i > 0 and sorted_nums[i] == sorted_nums[i - 1]:
                continue

            for j in range(i + 1, n - 2):
                if j > i + 1 and sorted_nums[j] == sorted_nums[j - 1]:
                    continue

                left = j + 1
                right = n - 1

                while left < right:
                    total = sorted_nums[i] + sorted_nums[j] + sorted_nums[left] + sorted_nums[right]

                    if total < target:
                        left += 1
                    elif total > target:
                        right -= 1
                    else:
                        ans.append([sorted_nums[i], sorted_nums[j], sorted_nums[left], sorted_nums[right]])
                        left += 1
                        right -= 1

                        while left < right and sorted_nums[left] == sorted_nums[left - 1]:
                            left += 1
                        while left < right and sorted_nums[right] == sorted_nums[right + 1]:
                            right -= 1
        return ans
