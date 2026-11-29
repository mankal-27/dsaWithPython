from typing import List


class Solution:
    def unionBruteForce(self, nums1: List[int], nums2: List[int]) -> List[int]:
        """Put everything in a set to drop duplicates, then sort.
        O((n + m) log(n + m)) time, O(n + m) space."""
        return sorted(set(nums1) | set(nums2))

    def unionOptimized(self, nums1: List[int], nums2: List[int]) -> List[int]:
        """Two pointers over the already-sorted inputs, skipping duplicates.
        O(n + m) time, O(1) extra space (besides the output)."""
        union: List[int] = []
        i = j = 0
        while i < len(nums1) or j < len(nums2):
            if j == len(nums2) or (i < len(nums1) and nums1[i] <= nums2[j]):
                value = nums1[i]
                i += 1
            else:
                value = nums2[j]
                j += 1
            if not union or union[-1] != value:
                union.append(value)
        return union
