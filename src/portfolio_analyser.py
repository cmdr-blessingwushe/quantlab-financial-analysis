import math

def validate_numeric(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be numeric")

    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite.")

def calculate_profit(purchase_price, current_price, shares):
    validate_numeric(purchase_price, "Purchase price")
    validate_numeric(current_price, "Current price")
    validate_numeric(shares, "Shares")

    # Check valid prices
    if purchase_price < 0:
        raise ValueError("Purchase price cannot be negative.")

    if current_price < 0:
        raise ValueError("Current price cannot be negative.")

    if shares < 0:
        raise ValueError("Shares cannot be negative.")

    profit = (current_price - purchase_price) * shares
    return profit

def calculate_percentage_return(purchase_price, current_price):
    validate_numeric(purchase_price, "Purchase price")
    validate_numeric(current_price, "Current price")

    # Check valid prices
    if purchase_price <= 0:
        raise ValueError("Purchase price must be greater than zero.")

    if current_price < 0:
        raise ValueError("Current price cannot be negative.")
    
    percentage_return = ((current_price - purchase_price) / purchase_price) * 100
    return percentage_return

def calculate_investment(purchase_price, shares):
    validate_numeric(purchase_price, "Purchase price")
    validate_numeric(shares, "Shares")

    # Check valid prices
    if purchase_price < 0:
        raise ValueError("Purchase price cannot be negative.")

    if shares < 0:
        raise ValueError("Shares cannot be negative.")
    

    original_investment = purchase_price * shares
    return original_investment 

def calculate_current_value(current_price, shares):
    validate_numeric(current_price, "Current price")
    validate_numeric(shares, "Shares")

    # Check valid prices
    if shares < 0:
        raise ValueError("Shares cannot be negative.")

    if current_price < 0:
        raise ValueError("Current price cannot be negative.")

    current_value = current_price * shares
    return current_value

def calculate_portfolio_return(total_investment, total_current_value):
    validate_numeric(total_investment, "Total investment")
    validate_numeric(total_current_value, "Total current value")

    if total_investment <= 0:
        raise ValueError("Total investment must be greater than zero.")

    if total_current_value < 0:
        raise ValueError("Total current value cannot be negative.")

    portfolio_return = ( (total_current_value - total_investment) / total_investment ) * 100
    return portfolio_return

def main():

    portfolio = {
        "Apple": {
            "purchase_price": 200,
            "current_price": 215,
            "shares": 5
        },

        "Microsoft": {
            "purchase_price": 400,
            "current_price": 440,
            "shares": 2
        },

        "Nvidia": {
            "purchase_price": 150,
            "current_price": 135,
            "shares": 10
        }
    }

    total_profit = 0
    total_investment = 0
    total_current_value = 0

    for stock in portfolio:
        
        purchase = portfolio[stock]['purchase_price']
        current = portfolio[stock]['current_price']
        shares = portfolio[stock]['shares']
        profit = calculate_profit(purchase, current, shares)
        percentage_return = calculate_percentage_return(purchase, current)
        original_investment = calculate_investment(purchase, shares)
        current_value = calculate_current_value(current, shares)

        print(f"Stock: {stock}")
        print(f"Purchase price: {purchase}")
        print(f"Current price: {current}")
        print(f"Profit: {profit}")
        print(f"Percentage return: {percentage_return}%")

        if profit > 0:
            print("Status: PROFITABLE\n")
        elif profit < 0:
            print("Status: LOSS\n")
        else:
            print("Status: BREAK-EVEN\n")

        total_profit += profit
        total_investment += original_investment
        total_current_value += current_value

    portfolio_return = calculate_portfolio_return(total_investment, total_current_value)

    print(f"Total Portfolio Profit/Loss: ${total_profit}")
    print(f"Total Investment: ${total_investment}")
    print(f"Total Current Value: ${total_current_value}")
    print(f"Overall Portfolio Return: {portfolio_return:.2f}%")

if __name__ == "__main__":
    main()
    