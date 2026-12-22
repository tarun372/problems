class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)
        if k <= 0 or n < 2:
            return 0

        # At most n // 2 disjoint profitable trades fit in n days
        if k >= n // 2:
            profit = 0
            for i in range(1, n):
                if prices[i] > prices[i - 1]:
                    profit += prices[i] - prices[i - 1]
            return profit

        # buy[t]: best balance holding 1 share during transaction t
        # sell[t]: best balance after completing at most t transactions
        buy = [float("-inf")] * (k + 1)
        sell = [0] * (k + 1)

        for price in prices:
            for t in range(1, k + 1):
                if sell[t - 1] - price > buy[t]:
                    buy[t] = sell[t - 1] - price
                if buy[t] + price > sell[t]:
                    sell[t] = buy[t] + price

        return sell[k]