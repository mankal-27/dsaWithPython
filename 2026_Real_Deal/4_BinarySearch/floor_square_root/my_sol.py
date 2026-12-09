class Solution:
    def floorSqrt(self, x:int) -> int:
        if x < 2:
            return x
        low, high = 1, x // 2
        ans = 1

        while low <= high:
            mid = low + (high - low) // 2
            sq = mid * mid

            # BUG: compares sq with mid instead of with x.
            # mid*mid == mid is only true for mid == 1, so this never finds the root.
            if sq == mid:
                return mid
            # BUG: same mistake, should be `sq < x`. As written, sq < mid is never
            # true for mid >= 1, so everything goes to the else branch and high shrinks to 0.
            elif sq < mid:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
        # Result: always returns 1 for x >= 2 (e.g. x=16 -> 1, expected 4).
        return ans
