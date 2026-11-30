
trades = [
    {"symbol": "INFY", "side": "BUY", "quantity": 10, "price": 1500},
    {"symbol": "TCS", "side": "BUY", "quantity": 5, "price": 3800},
    {"symbol": "INFY", "side": "SELL", "quantity": 4, "price": 1550},
    {"symbol": "WIPRO", "side": "BUY", "quantity": 20, "price": 450},
    {"symbol": "TCS", "side": "SELL", "quantity": 2, "price": 3900}
]


def calculate():

    holdings = {}
    invested = {}
    buy_quantity = {}

    for t in trades:
        symbol = t["symbol"]
        quantity = t["quantity"]
        price = t["price"]

        if symbol not in holdings:
            holdings[symbol] = 0
            invested[symbol] = 0
            buy_quantity[symbol] = 0

        if t["side"] == "BUY":
            holdings[symbol] += quantity
            invested[symbol] += quantity * price
            buy_quantity[symbol] += quantity

        else:
            holdings[symbol] -= quantity

    return holdings, invested, buy_quantity


def show_holdings():

    holdings, invested, buy_quantity = calculate()

    print("\nSymbol\tNet Qty\tAverage Buy Price")
    print("----------------------------------------")

    for symbol in holdings:

        if holdings[symbol] != 0:

            avg_price = invested[symbol] / buy_quantity[symbol]

            print(symbol, "\t", holdings[symbol], "\t", round(avg_price, 2))


def add_trade():

    symbol = input("Enter stock symbol: ").upper()
    side = input("Enter BUY or SELL: ").upper()

    if side != "BUY" and side != "SELL":
        print("Invalid side!")
        return

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))

        if quantity <= 0 or price <= 0:
            print("Quantity and price must be positive!")
            return

    except ValueError:
        print("Enter valid numbers!")
        return

    holdings, invested, buy_quantity = calculate()

    if side == "SELL":

        current_quantity = holdings.get(symbol, 0)

        if quantity > current_quantity:
            print("Cannot sell more than you hold!")
            return

    new_trade = {
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "price": price
    }

    trades.append(new_trade)

    print("Trade added successfully!")
    show_holdings()


while True:

    print("\n===== STOCK HOLDINGS MENU =====")
    print("1. Show Holdings")
    print("2. Add a Trade")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_holdings()

    elif choice == "2":
        add_trade()

    elif choice == "3":
        print("Exiting!")
        break

    else:
        print("Invalid choice!")
