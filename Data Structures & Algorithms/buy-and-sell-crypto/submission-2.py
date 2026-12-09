class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minprice = prices[0]
        profit = 0
        for x in prices:
            minprice= min(minprice, x)
            profit = max(profit, x - minprice)
        return profit
        