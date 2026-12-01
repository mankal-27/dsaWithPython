class Solution:
    def sum_highest_and_lowest_frequency(self, arr:list[int]) -> int:
        freq:dict[int, int] = {}
        for x in arr:
            freq[x] = freq.get(x, 0) + 1

        max_freq = 0
        min_freq = len(arr)

        for count in freq.values():
            if count > max_freq:
                max_freq = count
            if count < min_freq:
                min_freq = count

        return max_freq + min_freq