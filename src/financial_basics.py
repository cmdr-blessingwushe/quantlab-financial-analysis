stock_name = "Apple"

purchase_price = 116
current_price = 150
investment = 1000

profit_per_share = current_price - purchase_price


percentage_return = (profit_per_share / purchase_price) * 100
investment_gain = investment * (percentage_return / 100)

print("Stock: ", stock_name)
print(f"Profit: {profit_per_share:.2f}")
print(f"Return: {percentage_return:.2f}%")
print(f"Investment gain: ${investment_gain:.2f}")