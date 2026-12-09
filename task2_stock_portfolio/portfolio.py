"""Task 2: Stock portfolio tracker with CSV transaction summary."""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("sample_stock_prices.csv")
OUTPUT_FILE = Path(__file__).with_name("portfolio_summary.csv")


def load_prices():
    """Load sample ticker prices from the included CSV file."""
    prices = {}
    try:
        with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                prices[row["ticker"].strip().upper()] = float(row["current_price"])
    except FileNotFoundError:
        print(f"Price dataset not found: {DATA_FILE}")
    return prices


def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Enter a number greater than zero.")
        except ValueError:
            print("Please enter a valid number.")


def collect_holding(prices):
    ticker = input("\nStock ticker symbol: ").strip().upper()
    if not ticker:
        print("Ticker cannot be empty.")
        return None

    buy_price = get_positive_number("Purchase price per share: ")
    quantity = get_positive_number("Number of shares: ")

    if ticker in prices:
        current_price = prices[ticker]
        print(f"Sample current price for {ticker}: {current_price:.2f}")
        change = input("Use this sample price? (y/n): ").strip().lower()
        if change == "y":
            pass
        else:
            current_price = get_positive_number("Enter current price per share: ")
    else:
        print("Ticker is not in the sample dataset.")
        current_price = get_positive_number("Enter current price per share: ")

    invested = buy_price * quantity
    market_value = current_price * quantity
    gain_loss = market_value - invested
    percentage = (gain_loss / invested) * 100

    return {
        "ticker": ticker,
        "buy_price": buy_price,
        "quantity": quantity,
        "current_price": current_price,
        "invested": invested,
        "market_value": market_value,
        "gain_loss": gain_loss,
        "gain_loss_percent": percentage,
    }


def save_summary(holdings):
    fields = [
        "ticker", "buy_price", "quantity", "current_price",
        "invested", "market_value", "gain_loss", "gain_loss_percent"
    ]
    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for holding in holdings:
            writer.writerow(holding)


def main():
    print("===== STOCK PORTFOLIO PERFORMANCE TRACKER =====")
    prices = load_prices()
    holdings = []

    while True:
        holding = collect_holding(prices)
        if holding:
            holdings.append(holding)
        more = input("\nAdd another stock? (y/n): ").strip().lower()
        if more != "y":
            break

    if not holdings:
        print("No portfolio entries were added.")
        return

    total_invested = sum(item["invested"] for item in holdings)
    total_value = sum(item["market_value"] for item in holdings)
    total_gain_loss = total_value - total_invested
    total_percentage = (total_gain_loss / total_invested) * 100 if total_invested else 0

    print("\n---------------- PORTFOLIO SUMMARY ----------------")
    for item in holdings:
        print(
            f'{item["ticker"]}: invested ₹{item["invested"]:.2f} | '
            f'value ₹{item["market_value"]:.2f} | '
            f'P/L ₹{item["gain_loss"]:.2f} '
            f'({item["gain_loss_percent"]:.2f}%)'
        )
    print("---------------------------------------------------")
    print(f"Total invested : ₹{total_invested:.2f}")
    print(f"Current value  : ₹{total_value:.2f}")
    print(f"Total gain/loss: ₹{total_gain_loss:.2f} ({total_percentage:.2f}%)")

    save_summary(holdings)
    print(f"\nCSV summary saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
