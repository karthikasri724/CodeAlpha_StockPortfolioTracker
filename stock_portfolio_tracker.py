#  =============================================================
#   STOCK PORTFOLIO TRACKER — CodeAlpha Python Internship Task 2
#   Author: Karthikasri L  |  ID: CA/DF1/125974
#  =============================================================

# Hardcoded dictionary of stock prices (Stock Symbol : Price per share)
STOCK_PRICES = {
    "AAPL": 180,   # Apple
    "TSLA": 250,   # Tesla
    "GOOG": 140,   # Google
    "AMZN": 130,   # Amazon
    "MSFT": 320,   # Microsoft
}


def show_available_stocks():
    """Display all available stocks and their prices."""
    print("\n📈 Available Stocks:")
    print("-" * 30)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<6} : ${price}")
    print("-" * 30)


def get_user_portfolio():
    """Take stock names and quantities from the user."""
    portfolio = {}  # Stores {stock: quantity}

    print("\nEnter stock symbols and quantities you want to buy.")
    print("Type 'done' when finished.\n")

    while True:
        stock = input("Enter stock symbol (or 'done' to finish): ").upper().strip()

        if stock == "DONE":
            break

        if stock not in STOCK_PRICES:
            print(f"⚠️  '{stock}' not found in our stock list. Please try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock}: "))
            if quantity <= 0:
                print("⚠️  Quantity must be a positive number.")
                continue
        except ValueError:
            print("⚠️  Please enter a valid number.")
            continue

        # Add to portfolio (sum if entered again)
        portfolio[stock] = portfolio.get(stock, 0) + quantity
        print(f"✅ Added {quantity} shares of {stock}\n")

    return portfolio


def calculate_investment(portfolio):
    """Calculate total investment and return a detailed breakdown."""
    breakdown = []
    total = 0

    for stock, quantity in portfolio.items():
        price = STOCK_PRICES[stock]
        cost = price * quantity
        total += cost
        breakdown.append((stock, quantity, price, cost))

    return breakdown, total


def display_summary(breakdown, total):
    """Print a clean summary of the investment."""
    print("\n" + "=" * 45)
    print("           📊 PORTFOLIO SUMMARY")
    print("=" * 45)
    print(f"{'Stock':<8}{'Qty':<8}{'Price':<10}{'Cost':<10}")
    print("-" * 45)

    for stock, quantity, price, cost in breakdown:
        print(f"{stock:<8}{quantity:<8}${price:<9}${cost}")

    print("-" * 45)
    print(f"💰 TOTAL INVESTMENT: ${total}")
    print("=" * 45)


def save_to_file(breakdown, total):
    """Save the portfolio summary to a text file."""
    save = input("\nDo you want to save this summary to a file? (yes/no): ").lower().strip()

    if save in ["yes", "y"]:
        with open("portfolio_summary.txt", "w") as file:
            file.write("STOCK PORTFOLIO SUMMARY\n")
            file.write("=" * 45 + "\n")
            file.write(f"{'Stock':<8}{'Qty':<8}{'Price':<10}{'Cost':<10}\n")
            file.write("-" * 45 + "\n")

            for stock, quantity, price, cost in breakdown:
                file.write(f"{stock:<8}{quantity:<8}${price:<9}${cost}\n")

            file.write("-" * 45 + "\n")
            file.write(f"TOTAL INVESTMENT: ${total}\n")

        print("✅ Summary saved to 'portfolio_summary.txt'")
    else:
        print("👍 Okay, not saving to file.")


def main():
    """Main program flow."""
    print("=" * 45)
    print("     📈 STOCK PORTFOLIO TRACKER 📈")
    print("=" * 45)

    show_available_stocks()

    portfolio = get_user_portfolio()

    if not portfolio:
        print("\n⚠️  No stocks were added. Exiting program.")
        return

    breakdown, total = calculate_investment(portfolio)
    display_summary(breakdown, total)
    save_to_file(breakdown, total)

    print("\n🎉 Thank you for using Stock Portfolio Tracker!")


# Run the program
if __name__ == "__main__":
    main()
