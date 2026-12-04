class Solution:
    def subArrayWithXorK(self, nums, k):
        prefix_counts = {0: 1}
        current_xor = 0
        count = 0

        for num in nums:
            current_xor ^= num
            target = current_xor ^ k
            if target in prefix_counts:
                count += prefix_counts[target]
            prefix_counts[current_xor] = prefix_counts.get(current_xor, 0) + 1
        return count