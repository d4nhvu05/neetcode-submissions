class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        minprice = prices[0]
        for x in prices:
            minprice = min(minprice, x)
            maxprofit = max(x-minprice, maxprofit)
        return maxprofit
        