class Solution:
    def floor_sqrt_brute(self, x: int) -> int:
        """Try every candidate; keep the largest i with i*i <= x."""
        answer = 0
        for candidate in range(1, x + 1):
            if candidate * candidate > x:
                break
            answer = candidate
        return answer

    def floor_sqrt_optimized(self, x: int) -> int:
        """Binary search on the answer in [1, x // 2]; record the last mid with mid*mid <= x."""
        if x < 2:
            return x
        low, high = 1, x // 2
        answer = 1
        while low <= high:
            mid = low + (high - low) // 2
            square = mid * mid
            if square == x:
                return mid
            if square < x:
                answer = mid
                low = mid + 1
            else:
                high = mid - 1
        return answer

    floorSqrt = floor_sqrt_optimized
