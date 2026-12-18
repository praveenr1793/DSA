from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Edge Case 1: Empty list or only 1 day (cannot complete a buy + sell)
        if not prices or len(prices) < 2:
            return 0

        i = 0
        n = len(prices)
        max_profit = 0

        # Stop at n - 1 because we always compare prices[i] with prices[i + 1]
        while i < n - 1:
            # 1. Slide down to find the local valley (skipping flat plateaus)
            while i < n - 1 and prices[i] >= prices[i + 1]:
                i += 1
            valley = prices[i]

            # 2. Climb up to find the local peak (skipping flat plateaus)
            while i < n - 1 and prices[i] <= prices[i + 1]:
                i += 1
            peak = prices[i]

            # Add profit (if array ended on a valley, peak == valley, adding 0)
            max_profit += peak - valley

        return max_profit


from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        for i in range(1, len(prices)):
            # If today's price is higher than yesterday's, collect the profit
            if prices[i] > prices[i - 1]:
                max_profit += prices[i] - prices[i - 1]

        return max_profit
