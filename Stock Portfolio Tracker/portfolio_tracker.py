import csv

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
}


def main():
    print("=== Stock Portfolio Tracker ===")
    print("Available stocks:", ", ".join(stock_prices.keys()))

    try:
        count = int(input("How many different stocks do you want to enter? "))
        if count <= 0:
            print("Please enter a positive number.")
            return
    except ValueError:
        print("Invalid number. Exiting.")
        return

    portfolio = []
    total_value = 0

    for i in range(count):
        print(f"\nStock #{i + 1}")
        symbol = input("Enter stock symbol: ").strip().upper()

        if symbol not in stock_prices:
            print(f"'{symbol}' is not in the price list. Skipping.")
            continue

        try:
            qty = int(input(f"Enter quantity of {symbol} shares: "))
            if qty <= 0:
                print("Quantity must be positive. Skipping.")
                continue
        except ValueError:
            print("Invalid quantity. Skipping.")
            continue

        price = stock_prices[symbol]
        value = price * qty
        total_value += value
        portfolio.append((symbol, qty, price, value))

    if not portfolio:
        print("\nNo valid stocks entered.")
        return

    print("\n=== Portfolio Summary ===")
    print(f"{'Stock':<8}{'Qty':<8}{'Price':<10}{'Total':<10}")
    print("-" * 36)
    for symbol, qty, price, value in portfolio:
        print(f"{symbol:<8}{qty:<8}${price:<9}${value:<9}")
    print("-" * 36)
    print(f"Total Portfolio Value: ${total_value}")

    save = input("\nDo you want to save the report? (yes/no): ").strip().lower()
    if save in ("y", "yes"):
        fmt = input("Save as (txt/csv)? ").strip().lower()
        try:
            if fmt == "csv":
                with open("portfolio_report.csv", "w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(["Stock", "Quantity", "Price", "Total"])
                    for row in portfolio:
                        writer.writerow(row)
                    writer.writerow([])
                    writer.writerow(["", "", "Total Value", total_value])
                print("Saved to portfolio_report.csv")
            else:
                with open("portfolio_report.txt", "w") as f:
                    f.write("=== Portfolio Report ===\n")
                    for symbol, qty, price, value in portfolio:
                        f.write(f"{symbol:<8}{qty:<8}${price:<9}${value:<9}\n")
                    f.write(f"\nTotal Portfolio Value: ${total_value}\n")
                print("Saved to portfolio_report.txt")
        except OSError as e:
            print(f"Could not save file: {e}")


if __name__ == "__main__":
    main()