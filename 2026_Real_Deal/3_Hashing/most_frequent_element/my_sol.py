class Solution:
    def most_frequency_element(self, nums):
        if not nums:
            return None
        freq: dict[int, int] = {}
        for x in nums:
            freq[x] = freq.get(x, 0) + 1

        best_elem = nums[0]
        # BUG-NOTE: nums[0] as the default is fine, but the tie-break below is wrong
        max_freq = 0

        for elem, count in freq.items():
            if count > max_freq or (count == max_freq and elem < best_elem):  # BUG: compares value with a FREQUENCY; must be `elem < best_elem`
                max_freq = count
                best_elem = elem
        return best_elem