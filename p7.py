# Level 2 (Level Up): Trade Summary Using Dictionaries
# Use this data:
# trades = [
#     {"symbol": "INFY", "side": "BUY", "quantity": 10, "price": 1500},
#     {"symbol": "TCS", "side": "BUY", "quantity": 5, "price": 3800},
#     {"symbol": "INFY", "side": "SELL", "quantity": 4, "price": 1550},
#     {"symbol": "WIPRO", "side": "BUY", "quantity": 20, "price": 450},
#     {"symbol": "TCS", "side": "SELL", "quantity": 2, "price": 3900},
# ]
# Write functions and print:



trades = [
    {"symbol": "INFY", "side": "BUY", "quantity": 10, "price": 1500},
    {"symbol": "TCS", "side": "BUY", "quantity": 5, "price": 3800},
    {"symbol": "INFY", "side": "SELL", "quantity": 4, "price": 1550},
    {"symbol": "WIPRO", "side": "BUY", "quantity": 20, "price": 450},
    {"symbol": "TCS", "side": "SELL", "quantity": 2, "price": 3900},
 ]

def total_value(trades, side):
    total = 0
    for trade in trades :
        if trade["side"] == side:
            total += trade["price"] * trade["quantity"]
    return total
   
print(total_value(trades, "BUY"))
print(total_value(trades, "SELL"))

 #•highest_value_trade(trades) returns the trade with the highest value.

def highest_value_trade(trades):
    return max(trades, key = lambda t: t["quantity"] * t["price"])
print(highest_value_trade(trades))
 
# •unique_symbols(trades) returns the symbols without duplicates, sorted.

def unique_symbols(trades):
    
    return sorted(set(t["symbol"] for t in trades))
print(unique_symbols(trades))

#Use a list comprehension to make a ist of all BUY trades only.
buy_trades = [t for t in trades if t["side"] == "BUY"]
print (buy_trades)

# •Print all trades sorted by trade value, highest first, in a neat format.
print (trades)
new= (sorted(trades, key = lambda t: t["quantity"] * t["price"], reverse=True))
print(new)

# Check: Total BUY value 43000, total SELL value 14000, highest value trade
#  is TCS BUY (19000), unique symbols are INFY, TCS, WIPRO.