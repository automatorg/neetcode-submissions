class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = float('inf')
        best = 0
        for price in prices:
            if price < minimum:
                minimum = price
            else:
                best = max(best, price - minimum)
        return best