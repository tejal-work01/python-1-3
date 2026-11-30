# Assignment 2: Trade Value Calculator (Easy)
# Ask for stock symbol, quantity and price per share.
# Calculate trade value = quantity x price.
# Brokerage is 0.1% of trade value. Calculate it.
# Print a clear summary showing symbol, quantity, price, trade value, brokerage and total amount (trade value + brokerage).
# Check: Quantity 10 and price 1500 gives value 15000.00, brokerage 15.00, total 15015.00.


def trade_calc (stock_sym, quant, price):
    trade = quant * price
    brokerage = (0.1 * trade) / 100
    return trade, brokerage


stock_sym = str(input("enter stock symbol:"))
quant= int(input("enter quantity:"))
price= int(input("enter price per piece:"))

trade, brokerage = trade_calc (stock_sym, quant, price)

print ( "the stoc symbol is:", stock_sym)
print ( "the quantity:", quant)
print ( "the price is:", price)
print ( "the brokerage is:", brokerage)
print ( "the total amount is:", trade + brokerage)