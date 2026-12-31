class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minCost = prices[0]
        maxP = 0
        for j in prices[1:]:
            maxP = max(maxP, j - minCost)
            minCost = min(minCost, j)
        return maxP