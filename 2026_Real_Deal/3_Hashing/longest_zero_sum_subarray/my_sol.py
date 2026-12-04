class Solution:
    # BUG 1: missing `self` -> Solution().max_len_zero_sum_subarray(arr) raises TypeError.
    def max_len_zero_sum_subarray(arr: list[int]) -> int:
        prefix_sum = 0
        max_len = 0
        first_index: dict[int, int] = {0: -1}

        for i, num in enumerate(arr):
            prefix_sum += num

            if prefix_sum in first_index:
                length = i - first_index[prefix_sum]
                if length > max_len:
                    max_len = length
                # BUG 2: this `else` pairs with `if length > max_len`, not `if prefix_sum in first_index`.
                # It OVERWRITES the earliest index of a seen prefix (shrinks later lengths)...
                else:
                    first_index[prefix_sum] = i
            # BUG 3: ...and a NEW prefix is never stored, so e.g. [1, 2, -2, -1... ] style repeats are missed.
            # Fix: `else: first_index[prefix_sum] = i` attached to the outer `if`.
        return max_len
