class Solution:
    def findMinBruteForce(slef, arr):
        lowest = float("inf")
        for val in arr:
            if val < lowest:
                lowest = val
        return lowest

    def findMinOptimized(self, arr):
        left, right = 0, len(arr) - 1
        lowest = float("inf")

        while left <= right:
            mid = left + (right - left) // 2

            if arr[left] <= arr[right]:
                lowest = min(lowest, arr[left])
                break

            if arr[left] <= arr[mid]:
                lowest = min(lowest, arr[left])
                left = mid + 1
            else:
                lowest = min(lowest, arr[mid])
                right = mid - 1
        return lowest