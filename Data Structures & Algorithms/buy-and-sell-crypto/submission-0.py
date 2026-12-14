class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        k = 1
        profit = 0
        while k < len(prices):
            temp = prices[k] - prices[i]
            if temp >= profit:
                profit = temp
            if prices[k] <= prices[i]:
                i = k
            k+=1
        return profit


            