class Solution:
    # BUG 1: missing `self` -> Solution().second_most_frequent_element(arr) raises TypeError.
    def second_most_frequent_element(arr: list[int]) -> int:
        # BUG 2: returns None for empty input but -1 for "no second" elsewhere; be consistent (-1).
        if not arr:
            return None
        freq:dict[int, int] = {}
        for x in arr:
            freq[x] = freq.get(x, 0) + 1

        max_freq = 0
        second_freq = 0

        # NOTE: the two-variable tracking is correct for distinct frequencies (fixed version keeps it).
        for count in freq.values():
            if count > max_freq:
                second_freq = max_freq
                max_freq = count
            if count < max_freq and count > second_freq:
                second_freq = count

        if second_freq == 0:
            return -1

        best_elem: int | None = None

        for elem, count in freq.items():
            if count == second_freq:
                if best_elem is None or elem < best_elem:
                    best_elem = elem

        return best_elem if best_elem is not None else -1 