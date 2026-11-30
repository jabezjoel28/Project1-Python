import csv
from datetime import datetime

# Sample prices are fixed values for this educational project.
# They are not live market prices.
STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOGL": 140.00,
    "MSFT": 420.00,
    "AMZN": 175.00,
}


def get_positive_quantity(prompt):
    """Read a positive whole-number quantity from the user."""
    while True:
        value = input(prompt).strip()
        try:
            quantity = int(value)
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue
            return quantity
        except ValueError:
            print("Please enter a valid whole number.")


def track_portfolio():
    portfolio = {}

    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("Available stocks and sample prices:")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol}: ${price:,.2f}")

    print("\nEnter the stocks you own.")
    print("Type DONE when you have finished.\n")

    while True:
        symbol = input("Stock symbol: ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print("That symbol is not in the available stock list.")
            continue

        quantity = get_positive_quantity(f"Quantity of {symbol}: ")
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.")

    if not portfolio:
        print("\nNo stocks were entered. Nothing to calculate.")
        return

    print("\n--------------- PORTFOLIO SUMMARY ---------------")
    print(f"{'STOCK':<10}{'QUANTITY':>10}{'PRICE':>15}{'TOTAL':>15}")
    print("-" * 50)

    grand_total = 0.0
    rows = []

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = quantity * price
        grand_total += value
        print(f"{symbol:<10}{quantity:>10}{price:>15,.2f}{value:>15,.2f}")
        rows.append([symbol, quantity, f"{price:.2f}", f"{value:.2f}"])

    print("-" * 50)
    print(f"{'TOTAL INVESTMENT':<35}${grand_total:>14,.2f}")

    save = input("\nSave this report to portfolio_report.csv? (y/n): ").strip().lower()
    if save == "y":
        filename = "portfolio_report.csv"
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Stock", "Quantity", "Price per Share (USD)", "Investment Value (USD)"])
            writer.writerows(rows)
            writer.writerow([])
            writer.writerow(["Generated", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
            writer.writerow(["Total Investment (USD)", f"{grand_total:.2f}"])
        print(f"Report saved successfully as {filename}.")

    print("\nNote: The stock prices are hardcoded sample values, not real-time prices.")


if __name__ == "__main__":
    track_portfolio()
