from typing import List


class Solution:
    def intersectionBruteForce(self, nums1: List[int], nums2: List[int]) -> List[int]:
        """For each element of nums1, find an unused equal element in nums2.
        O(n * m) time, O(m) space for the used flags."""
        used = [False] * len(nums2)
        common: List[int] = []
        for value in nums1:
            for j, other in enumerate(nums2):
                if other == value and not used[j]:
                    used[j] = True
                    common.append(value)
                    break
        return common

    def intersectionOptimized(self, nums1: List[int], nums2: List[int]) -> List[int]:
        """Two pointers over the sorted inputs.
        O(n + m) time, O(1) extra space (besides the output)."""
        common: List[int] = []
        i = j = 0
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                i += 1
            elif nums1[i] > nums2[j]:
                j += 1
            else:
                common.append(nums1[i])
                i += 1
                j += 1
        return common


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([1, 2, 2, 3, 5], [2, 2, 4, 5], [2, 2, 5]),
        ([1, 2, 3], [4, 5], []),
        ([], [1, 2], []),
    ]
    for a, b, expected in cases:
        assert s.intersectionBruteForce(a, b) == expected
        assert s.intersectionOptimized(a, b) == expected
    print("all ok")
