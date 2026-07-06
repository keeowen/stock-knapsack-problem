# stock-knapsack-problem
Applying the knapsack problem to buying Australian stocks

With Australian stock exchanges, it is common to impose a brokerage fee on any purchases above $1000 within a single day (ex. CMC Markets). To avoid this fee, you have to make purchases of under $1000 per stock per day. 

This means that you can end up having irregular amounts of cash sitting in your account leftover after a purchase, since you'll basically never get a purchase line up to $1000 exactly. This presents a knapsack problem where we want the least amount of leftover cash and most purchased stocks. 

For example, if we have $1001 in our account and two stocks that cost $400 and $150 each, it is optimal to buy one share of $400 and four shares of $150 as this leaves the least amount of leftover cash. This presents us with more value than if we just bought copies of one stock.

