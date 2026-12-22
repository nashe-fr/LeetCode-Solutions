class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        left, right = 1, max(piles)

        while left < right:
            mid = (left + right) // 2
            hours = sum((p + mid - 1) // mid for p in piles)

            if hours <= h:
                right = mid      # mid works; try to find a smaller speed
            else:
                left = mid + 1   # too slow; need a faster speed

        return left