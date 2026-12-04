class Solution:
    def longest_subarray_with_sum_k(self, nums:list[int], k:int)-> int:
        prefix_sum = 0
        max_len = 0
        first_index: dict[int, int] = {0: -1}

        for i, num in enumerate(nums):
            prefix_sum += num

            target = prefix_sum - k
            if target in first_index:
                length = i - first_index[target]
                if length > max_len:
                    max_len = length

            if prefix_sum not in first_index:
                first_index[prefix_sum] = i

        return max_len