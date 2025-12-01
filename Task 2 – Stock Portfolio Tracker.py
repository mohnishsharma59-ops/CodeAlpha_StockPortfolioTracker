# Task 2 – Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "INFY": 1600,
    "TATA": 950
}

print("📈 Welcome to Stock Portfolio Tracker")

total_investment = 0

while True:
    stock = input("\nEnter stock name (AAPL/TSLA/GOOG/INFY/TATA): ").upper()

    if stock not in stock_prices:
        print("❌ Stock not available. Try again.")
        continue

    qty = int(input("Enter quantity: "))

    price = stock_prices[stock]
    cost = price * qty
    total_investment += cost

    print(f"✔️ You added {qty} shares of {stock} worth ₹{cost}")

    more = input("Do you want to add more stocks? (yes/no): ").lower()
    if more == "no":
        break

print("\n========================")
print("💰 Total Investment:", total_investment)
print("========================")

# Optional: Save result in a text file
save = input("\nDo you want to save the result in a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w", encoding="utf-8") as file:
        file.write(f"Total Investment: ₹{total_investment}")
    print("📁 Result saved in portfolio.txt")
