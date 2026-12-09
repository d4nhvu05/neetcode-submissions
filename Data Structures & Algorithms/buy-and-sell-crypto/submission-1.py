class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price=prices[0]
        profit=0
        for x in prices:
            profit= max(profit,x - min_price)
            min_price=min(min_price,x)
            
        return profit





        