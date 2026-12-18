"""Best Time to Buy and Sell Stock

Given daily stock prices, choose one day to buy and a later day to sell.
Return the largest profit you can make from that single trade, or 0 if no
trade would make a profit.

For each day, compute the profit from selling at today's price and buying at
the cheapest earlier price. Update the cheapest price after checking the sale
so that today's price is available as a buy price for later days.
Time O(n). Extra space O(1).

>>> max_profit([8, 2, 3, 6, 1, 5])
4
>>> max_profit([6, 4, 2])
0
"""


def max_profit(prices: list[int]) -> int:
    cheapest = float("inf")  # No buy price has been seen on the first day.
    best_profit = 0
    for price in prices:
        profit_today = price - cheapest
        best_profit = max(best_profit, profit_today)
        cheapest = min(cheapest, price)
    return best_profit


if __name__ == "__main__":
    print(max_profit([8, 2, 3, 6, 1, 5]))
    print(max_profit([6, 4, 2]))
    print(100 - float("inf"))  # A price minus the initial sentinel gives -inf.
