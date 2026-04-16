import csv

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "AMZN": 3300
}

portfolio = {}
total_investment = 0

# User input
n = int(input("Enter number of different stocks: "))

for i in range(n):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))
    
    if stock_name in stock_prices:
        portfolio[stock_name] = quantity
    else:
        print("❌ Stock not available in price list!")

# Calculation
print("\n----- Portfolio Summary -----")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_investment += value
    print(f"{stock}: {qty} shares × ${price} = ${value}")

print(f"\n💰 Total Investment Value = ${total_investment}")

# Ask user for saving option
choice = input("\nDo you want to save the result? (yes/no): ").lower()

if choice == "yes":
    file_type = input("Save as (txt/csv): ").lower()

    if file_type == "txt":
        with open("portfolio.txt", "w") as file:
            file.write("Stock Portfolio Summary\n")
            for stock, qty in portfolio.items():
                price = stock_prices[stock]
                value = price * qty
                file.write(f"{stock}: {qty} × {price} = {value}\n")
            file.write(f"\nTotal Investment = {total_investment}")
        
        print("✅ Saved as portfolio.txt")

    elif file_type == "csv":
        with open("portfolio.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Stock", "Quantity", "Price", "Total Value"])
            
            for stock, qty in portfolio.items():
                price = stock_prices[stock]
                value = price * qty
                writer.writerow([stock, qty, price, value])

            writer.writerow([])
            writer.writerow(["Total Investment", "", "", total_investment])
        
        print("✅ Saved as portfolio.csv")

    else:
        print("❌ Invalid file type selected!")

else:
    print("👍 Data not saved.")
