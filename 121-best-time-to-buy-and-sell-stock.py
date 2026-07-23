class Solution:
    def maxProfit(self, prices: List[int]) -> int:    
        mi = prices[0]
        bp = 0
        for price in prices:
            if price < mi:
                mi = price
            if price-mi > bp:
                bp = price-mi
        return bp
