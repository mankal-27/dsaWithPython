class Solution:
    def unionArray(self, nums1, nums2):
        a = sorted(nums1)
        b = sorted(nums2)
        res = []
        i = j = 0

        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                val = a[i]
                i += 1
            else:
                val = b[j]
                j += 1

            if not res or res[-1] != val:
                res.append(val)

        for x in a[i:] + b[j:]:
            if not res or res[-1] != x:
                res.append(x)

        return res

    def unionArrayOptimized(self, nums1, nums2):
        return sorted(set(nums1) | set(nums2))
    