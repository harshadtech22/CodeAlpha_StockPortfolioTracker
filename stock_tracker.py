
import requests
import csv
import os
from datetime import datetime

API_KEY = "e736f5e534054a9ab24d9b8d61c35c55"

API_URL = "https://api.twelvedata.com/price"

portfolio = []

def get_stock_price(symbol):

    params = {
        "symbol": symbol,
        "apikey": API_KEY
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        if "price" in data:
            return float(data["price"])

        print("API Error:", data.get("message", data))
        return None

    except requests.RequestException as e:
        print("Connection Error:", e)
        return None

def save_to_csv(portfolio):

    filename = "portfolio.csv"

    file_exists = os.path.isfile(filename)

    with open(filename, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists or os.path.getsize(filename) == 0:
            writer.writerow([
                "Date",
                "Stock",
                "Quantity",
                "Price",
                "Investment"
            ])

        for item in portfolio:

            writer.writerow([
                item["date"],
                item["symbol"],
                item["quantity"],
                item["price"],
                item["investment"]
            ])

    print("\nPortfolio saved successfully!")


def main():
    print("=" * 45)
    print("		STOCK PORTFOLIO TRACKER")
    print("=" * 45)

    print("\nAvailable Stocks:")
    print("AAPL - Apple")
    print("TSLA - Tesla")
    print("GOOG - Google")

    while True:
        symbol = input(
            "\nEnter stock symbol (or EXIT):"
        ).upper().strip()

        if symbol == "EXIT":
            break

        if symbol not in ["AAPL", "TSLA", "GOOG"]:
            print("Invalid stock symbol. Please try again.")
            continue

        price = get_stock_price(symbol)

        if price is None:
            print("Unable to fetch stock price. Try again.")
            continue

        print(f"Current Price of {symbol}: ${price:.2f}")

        try:
            quantity = int(input("Enter Share Quantity:"))
        except ValueError:
            print("Invalid quantity. Please enter a whole number.")
            continue
        investment = quantity * price

        portfolio.append({
            "date": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "investment": investment
        })

        print("\nStock Added Successfully!")
        print(f"Investment: ${investment:.2f}")

        choice = input(
            "\nAdd another stock? (yes/no): "
        ).lower().strip()

        if choice != "yes":
            break

    # Display portfolio summary
    if portfolio:

        print("\n" + "=" * 55)
        print("             PORTFOLIO SUMMARY")
        print("=" * 55)

        total = 0

        for item in portfolio:

            print(
                f"{item['symbol']} | "
                f"Quantity: {item['quantity']} | "
                f"Price: ${item['price']:.2f} | "
                f"Investment: ${item['investment']:.2f}"
            )

            total += item["investment"]

        print("-" * 55)
        print(f"TOTAL INVESTMENT: ${total:.2f}")

        save_to_csv(portfolio)

    else:
        print("\nNo stocks added to portfolio.")

    print("\nThank you for using Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()
		