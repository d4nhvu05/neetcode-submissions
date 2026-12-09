class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        minprice= prices[0]
        for x in prices:
            minprice = min(x, minprice)
            maxprofit = max(maxprofit, x - minprice)
        return maxprofit      