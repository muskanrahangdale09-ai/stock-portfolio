# ==========================================
# SPORTS STOCK PORTFOLIO TRACKER
# ==========================================

# Dictionary of sports stock prices
stock_prices = {
    "CRICKET": 200,
    "FOOTBALL": 180,
    "HOCKEY": 150,
    "TENNIS": 170,
    "BADMINTON": 140,
    "KABADDI": 120,
    "VOLLEYBALL": 160,
    "BASKETBALL": 190,
    "BASEBALL": 175,
    "RACING": 220
}

# Variable to store total investment
total_investment = 0

# Welcome message
print("===================================")
print(" SPORTS STOCK PORTFOLIO TRACKER ")
print("===================================")

# Display available sports stocks
print("\nAvailable Sports Stocks:\n")

for stock, price in stock_prices.items():
    print(stock, "=", price)

# Ask user how many stocks they want
num = int(input("\nHow many sports stocks do you want to buy? "))

# Loop for stock input
for i in range(num):

    print("\nStock", i + 1)

    stock_name = input("Enter sports stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    # Check if stock exists
    if stock_name in stock_prices:

        # Calculate investment
        investment = stock_prices[stock_name] * quantity

        # Add to total
        total_investment += investment

        # Display result
        print("Price of", stock_name, "=", stock_prices[stock_name])

        print("Investment in", stock_name, "=", investment)

    else:
        print("Sorry! Stock not available.")

# Final total
print("\n===================================")
print("TOTAL INVESTMENT VALUE =", total_investment)
print("===================================")

# Ask user to save result
save = input("\nDo you want to save result in file? (yes/no): ").lower()

if save == "yes":

    # Create text file
    file = open("sports_portfolio.txt", "w")

    file.write("SPORTS STOCK PORTFOLIO TRACKER\n")
    file.write("---------------------------------\n")

    file.write("Total Investment Value = ")
    file.write(str(total_investment))

    file.close()

    print("Result saved successfully in sports_portfolio.txt")

else:
    print("Result not saved.")

print("\nThank You for Using Sports Portfolio Tracker!")