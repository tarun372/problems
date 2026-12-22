class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        hold2 = hold1 = flat2 = flat1 = 0
        
        for i in range(len(prices) - 1, -1, -1):
            if -prices[i] + hold2 > flat2:
                flat2 = -prices[i] + hold2

            if prices[i] + flat1 > hold2:
                hold2 = prices[i] + flat1
            
            if -prices[i] + hold1 > flat1:
                flat1 = -prices[i] + hold1

            if prices[i] > hold1:
                hold1 = prices[i]

        return flat2