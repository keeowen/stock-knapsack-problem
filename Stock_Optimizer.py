from itertools import product
 
def to_cents(dollars):
    """Convert a dollar amount to whole cents (as an int) to avoid float rounding errors."""
    return round(dollars * 100)
 
def optimize_purchases(prices: dict, cash: float, daily_cap: float = 1000.0):
    """
    prices: dict of {ticker: price_per_share_in_dollars}
    cash: total cash available today, in dollars
    daily_cap: max $ you're allowed to spend per stock per day (brokerage-free threshold)
 
    Returns a dict with how many shares of each stock to buy, total spent, and leftover cash.
    """
    cash_c = to_cents(cash)
    cap_c = to_cents(daily_cap)
    price_c = {t: to_cents(p) for t, p in prices.items()}
 
    # max shares of each stock allowed before hitting the $1000 cap
    max_units = {t: cap_c // p for t, p in price_c.items()}
 
    tickers = list(prices.keys())
    best_spend = -1
    best_combo = None
 
    # Try every combination of share counts (0 up to max_units) for each stock
    ranges = [range(max_units[t] + 1) for t in tickers]
    for combo in product(*ranges):
        spend = sum(count * price_c[t] for count, t in zip(combo, tickers))
        if spend <= cash_c and spend > best_spend:
            best_spend = spend
            best_combo = combo
 
    return {
        "shares": dict(zip(tickers, best_combo)),
        "total_spent": best_spend / 100,
        "leftover": (cash_c - best_spend) / 100,
        "max_allowed_per_stock": {t: max_units[t] for t in tickers},
    }
 
 
if __name__ == "__main__":
    # Get user input
    cash = float(input("Enter your cash available (in dollars): "))
    
    ticker1 = input("Enter first stock ticker: ")
    price1 = float(input(f"Enter {ticker1} price per share: "))
    
    ticker2 = input("Enter second stock ticker: ")
    price2 = float(input(f"Enter {ticker2} price per share: "))
    
    prices = {ticker1: price1, ticker2: price2}
    result = optimize_purchases(prices, cash)
 
    print(f"Cash available: ${cash:.2f}\n")
    print("Max shares allowed per stock (due to $1000 cap):")
    for t, m in result["max_allowed_per_stock"].items():
        print(f"  {t}: {m} shares")
    print()
    print("Optimal purchase:")
    for t, n in result["shares"].items():
        print(f"  Buy {n} shares of {t}")
    print(f"\nTotal spent: ${result['total_spent']:.2f}")
    print(f"Leftover cash: ${result['leftover']:.2f}")