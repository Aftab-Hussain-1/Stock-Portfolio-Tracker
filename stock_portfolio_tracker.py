"""
Stock Portfolio Tracker
------------------------
A simple console program that lets the user build a stock portfolio,
calculates the total investment value, and optionally saves a
summary to a .txt or .csv file.

Key concepts used: dictionary, input/output, basic arithmetic, file handling.
"""

import csv

# ---------------------------------------------------------
# Hardcoded stock prices (in dollars per share)
# ---------------------------------------------------------
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 170,
    "MSFT": 410,
}


def show_available_stocks():
    """Print the list of stocks the user can choose from, with prices."""
    print("\nAvailable stocks:")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<6} ${price}")


def get_quantity(symbol):
    """
    Ask the user how many shares of a stock they own.
    Keeps asking until a valid non-negative number is entered.
    """
    while True:
        amount = input(f"Quantity of {symbol} you own: ").strip()
        try:
            quantity = int(amount)
            if quantity < 0:
                print("Quantity can't be negative. Try again.")
                continue
            return quantity
        except ValueError:
            print("Please enter a whole number.")


def build_portfolio():
    """
    Loop asking the user for stock symbols and quantities.
    Returns a dictionary like {"AAPL": 10, "TSLA": 5}.
    """
    portfolio = {}

    show_available_stocks()
    print("\nEnter stock symbols one at a time. Type 'done' when finished.")

    while True:
        symbol = input("\nStock symbol (or 'done'): ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' is not in our price list. "
                  f"Choose from: {', '.join(STOCK_PRICES.keys())}")
            continue

        quantity = get_quantity(symbol)

        if quantity == 0:
            print(f"Skipping {symbol} (quantity is 0).")
            continue

        # If the stock was already entered, add to the existing quantity
        if symbol in portfolio:
            portfolio[symbol] += quantity
        else:
            portfolio[symbol] = quantity

        print(f"Added {quantity} share(s) of {symbol}.")

    return portfolio


def calculate_total(portfolio):
    """
    Calculate the value of each holding and the total investment.
    Returns (rows, total) where rows is a list of
    (symbol, quantity, price, value) tuples.
    """
    rows = []
    total = 0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total += value
        rows.append((symbol, quantity, price, value))

    return rows, total


def display_summary(rows, total):
    """Print a neat summary table of the portfolio."""
    print("\n" + "=" * 50)
    print("PORTFOLIO SUMMARY")
    print("=" * 50)
    print(f"{'Symbol':<8}{'Qty':<8}{'Price':<10}{'Value':<10}")
    print("-" * 50)

    for symbol, quantity, price, value in rows:
        print(f"{symbol:<8}{quantity:<8}${price:<9}${value:<9}")

    print("-" * 50)
    print(f"Total investment value: ${total}")
    print("=" * 50)


def save_to_txt(rows, total, filename="portfolio_summary.txt"):
    """Save the portfolio summary to a plain text file."""
    with open(filename, "w") as f:
        f.write("PORTFOLIO SUMMARY\n")
        f.write("=" * 50 + "\n")
        f.write(f"{'Symbol':<8}{'Qty':<8}{'Price':<10}{'Value':<10}\n")
        f.write("-" * 50 + "\n")

        for symbol, quantity, price, value in rows:
            f.write(f"{symbol:<8}{quantity:<8}${price:<9}${value:<9}\n")

        f.write("-" * 50 + "\n")
        f.write(f"Total investment value: ${total}\n")

    print(f"Summary saved to '{filename}'")


def save_to_csv(rows, total, filename="portfolio_summary.csv"):
    """Save the portfolio summary to a CSV file."""
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Symbol", "Quantity", "Price", "Value"])

        for symbol, quantity, price, value in rows:
            writer.writerow([symbol, quantity, price, value])

        writer.writerow([])
        writer.writerow(["Total Investment", "", "", total])

    print(f"Summary saved to '{filename}'")


def offer_to_save(rows, total):
    """Ask the user if they'd like to save the results, and in what format."""
    choice = input(
        "\nWould you like to save this summary to a file? (y/n): "
    ).strip().lower()

    if choice != "y":
        print("Summary not saved.")
        return

    file_format = input(
        "Save as .txt or .csv? "
    ).strip().lower()

    if file_format == "csv":
        save_to_csv(rows, total)
    elif file_format == "txt":
        save_to_txt(rows, total)
    else:
        print("Unrecognized format. Defaulting to .txt")
        save_to_txt(rows, total)


def main():
    print("=" * 50)
    print("Welcome to the Stock Portfolio Tracker")
    print("=" * 50)

    portfolio = build_portfolio()

    if not portfolio:
        print("\nNo stocks were added. Exiting.")
        return

    rows, total = calculate_total(portfolio)
    display_summary(rows, total)
    offer_to_save(rows, total)

    print("\nThanks for using the Stock Portfolio Tracker. Goodbye!")


if __name__ == "__main__":
    main()
