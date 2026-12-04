def maxProfit(prices: list[int]) -> int:
    if not prices:
        return 0

    min_price = float("inf")
    max_profit = 0

    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > max_profit:
            max_profit = price - min_price

    return max_profit


if __name__ == "__main__":
    # Example 1
    prices1 = [7, 1, 5, 3, 6, 4]
    print(f"Input: {prices1} -> Output: {maxProfit(prices1)}")  # Output: 5

    # Example 2 (No profit possible)
    prices2 = [7, 6, 4, 3, 1]
    print(f"Input: {prices2} -> Output: {maxProfit(prices2)}")  # Output: 0
