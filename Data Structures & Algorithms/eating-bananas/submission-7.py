class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #speed: range between [max val in array, ... , 1]
        biggest = max(piles)

        low, high = 0, biggest - 1

        lowest_speed = float("inf")

        while low <= high:
            mid = (low + high) // 2
            hours = 0
            for banana in piles:
                hours += math.ceil(banana / (mid + 1))
            if hours <= h:
                lowest_speed = min(lowest_speed, (mid + 1))
                high = mid - 1
            else:
                low = mid + 1
        return lowest_speed