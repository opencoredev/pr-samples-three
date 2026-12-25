def total(prices):
    return sum(prices)


def average(prices):
    """Return the mean price, or zero for an empty list."""
    if not prices:
        return 0
    return total(prices) / len(prices)
