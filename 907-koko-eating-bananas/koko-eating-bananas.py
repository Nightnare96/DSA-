
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        res = high

        while low <= high:
            guess = (low + high) // 2

            hours = 0
            for i in range(len(piles)):
                hours += (piles[i] + guess - 1) // guess

            if hours <= h:
                res = guess
                high = guess - 1
            else:
                low = guess + 1

        return res
