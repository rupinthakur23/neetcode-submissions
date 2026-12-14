class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        start, profit = prices[0], 0

        for i in range(1, len(prices)):
            if prices[i] < start:
                start = prices[i]
            else:
                profit = max(profit, prices[i] - start)
        return profit