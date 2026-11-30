# Profit or Loss Checker (Easy to Medium)
#Ask for buy price, sell price and quantity.
# Calculate profit or loss = (sell price - buy price) x quantity.
# Use if / elif / else to print "Profit of ...", "Loss of ..." or "No profit, no loss".
# Check: Buy 100, Sell 110, Quantity 5 gives "Profit of 50.00".

def profit_loss (buy, sell, quant):
    if buy > sell : 
        loss = (buy - sell) * quant
        print ("loss of rupees:", loss)
    elif sell > buy :
        profit = ( sell - buy ) * quant
        print ("profit of rupees:", profit)

    else : 
        print ("no profit no loss")

buy = int(input("enter buying price:"))
sell = int(input("enter selling price:"))
quant = int(input("enter quantity:"))
profit_loss (buy, sell, quant)