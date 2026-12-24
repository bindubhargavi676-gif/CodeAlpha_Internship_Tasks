import os
stock_prices = {
    "TCS": 3500,
    "Infosys": 1800,
    "Wipro": 500,
    "HCL": 1600,
    "Reliance": 2900
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").strip()

    if stock_name.lower() == "done":
        break

    if stock_name not in stock_prices:
        print("Stock not available. Please try again.")
        continue

    quantity = int(input("Enter number of shares: "))

    investment = stock_prices[stock_name] * quantity

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    total_investment += investment

    print("Investment added successfully!")

print("\n----- Your Stock Portfolio -----")

for stock, quantity in portfolio.items():
    amount = stock_prices[stock] * quantity
    print(stock, "-", quantity, "shares - ₹", amount)

print("\nTotal Investment: ₹", total_investment)
print("Thank you for using Stock Portfolio Tracker!")

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Report\n")

    for stock, quantity in portfolio.items():
        amount = stock_prices[stock] * quantity
        file.write(f"{stock} - {quantity} shares - Rs. {amount}\n")

    file.write(f"\nTotal Investment: Rs. {total_investment}\n")

print("Portfolio saved successfully!")
print("File location:", os.getcwd())

