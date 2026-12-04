class Solution:
    def longest_consecutive(self, nums:list[int]) -> int:
        if not nums:
            return 0

        num_set = set(nums)
        longest = 0

        for num in num_set:
            if num - 1 not in num_set:
                curr = num
                streak = 1

                while curr + 1 in num_set:
                    curr += 1
                    streak += 1

                # BUG: compares/stores curr (the last value) instead of streak (the length).
                # [1,2,3,4] would return 4 by luck, but [100,101] returns 101, not 2. Fix: use streak.
                if curr > longest:
                    longest = curr
        return longest
