# Stock Portfolio Tracker

A console-based program to build a simple stock portfolio, calculate its total value, and optionally export a summary to `.txt` or `.csv`.

## Features

- Choose from a predefined list of stocks with fixed prices.
- Enter quantities for each stock you own (adds up if entered more than once).
- Calculates per-stock value and total portfolio value.
- Displays a neat formatted summary table.
- Optionally saves the summary as a `.txt` or `.csv` file.

## Requirements

- Python 3.x (uses only the built-in `csv` module)

## How to Run

```bash
python stock_portfolio_tracker.py
```

## Available Stocks (hardcoded prices)

| Symbol | Price ($) |
|--------|-----------|
| AAPL   | 180       |
| TSLA   | 250       |
| GOOGL  | 140       |
| AMZN   | 170       |
| MSFT   | 410       |

You can edit the `STOCK_PRICES` dictionary in the script to change these.

## Usage Flow

1. The program shows the available stocks and prices.
2. Enter a stock symbol (e.g., `AAPL`), then the quantity you own.
3. Type `done` when finished adding stocks.
4. View the summary table with total investment value.
5. Choose whether to save the summary, and in what format (`txt` or `csv`).

## Example

```
Stock symbol (or 'done'): AAPL
Quantity of AAPL you own: 10
Added 10 share(s) of AAPL.

Stock symbol (or 'done'): done

PORTFOLIO SUMMARY
==================================================
Symbol  Qty     Price     Value
--------------------------------------------------
AAPL    10      $180      $1800
--------------------------------------------------
Total investment value: $1800
==================================================
```

## Output Files

- `portfolio_summary.txt` — plain text summary
- `portfolio_summary.csv` — CSV file with symbol, quantity, price, value, and total

## Key Concepts Used

- Dictionaries for stock prices and portfolio storage
- Input validation (non-negative integers, valid stock symbols)
- Basic arithmetic for value calculations
- File handling (`txt` and `csv` output)
