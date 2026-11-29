class Solution:
    def rearrange_brute(self, nums):
        """O(n) time, O(n) space. Split into positives / negatives, then interleave."""
        positives = [x for x in nums if x > 0]
        negatives = [x for x in nums if x < 0]

        result = []
        for pos_value, neg_value in zip(positives, negatives):
            result.append(pos_value)
            result.append(neg_value)
        return result

    def rearrange_optimized(self, nums):
        """O(n) time, O(n) space (output only). Single pass, place directly by index."""
        result = [0] * len(nums)
        pos_index, neg_index = 0, 1

        for value in nums:
            if value > 0:
                result[pos_index] = value
                pos_index += 2
            else:
                result[neg_index] = value
                neg_index += 2
        return result


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([3, 1, -2, -5, 2, -4], [3, -2, 1, -5, 2, -4]),
        ([-1, 1], [1, -1]),
        ([1, -1, 2, -2], [1, -1, 2, -2]),
        ([-3, -2, 5, 4], [5, -3, 4, -2]),
    ]
    for arr, want in cases:
        for f in (s.rearrange_brute, s.rearrange_optimized):
            original = list(arr)
            assert f(original) == want, (f.__name__, arr)
            assert original == arr, "input mutated"
    print("all ok")
