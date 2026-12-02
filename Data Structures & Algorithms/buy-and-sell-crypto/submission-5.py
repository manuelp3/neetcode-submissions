class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        max_profit = 0

        while r < len(prices):
            diff = prices[r] - prices[l]
            max_profit = max(max_profit, diff)
            if diff < 0:
                l += 1
            else:
                r += 1
        return max_profit