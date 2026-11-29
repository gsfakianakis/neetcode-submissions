class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = max(prices) + 1
        max_price = 0 

        max_profit = 0

        for p in prices:
            if p < min_price:
                min_price = min(min_price, p)
                max_price = min_price
            
            max_price = max(max_price, p)

            max_profit = max(max_profit, p - min_price )

            

        return max_profit
        