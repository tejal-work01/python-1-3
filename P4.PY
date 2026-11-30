# Assignment 4: Daily Prices Report (Medium)
# •Create a list of 5 closing prices for a stock, for example [1500, 1520, 1490, 1535, 1510].
# •Use a for loop to print each price with its day number (Day 1, Day 2, ...).
# •Calculate and print the highest price, the lowest price and the average price.
# •Put the average calculation into a function named average_price(prices).

stock_list = [1500, 1520, 1490, 1535, 1510]
for i in range (0,len(stock_list)) :
    print ("day", i+1 , ":price today:" , stock_list[i] )

max = stock_list[0] 
min = stock_list[0]
for j in range(0,len(stock_list)) :
    if max > stock_list[j]:
        max = stock_list[j]

    if min < stock_list[j]:
        min = stock_list[j]
    
print ("highest number:" , max)    
print ("lowest number:" , min)

sum= 0
def average_price(prices):
    for k in range(0,len(prices)):
        sum =+ prices[k]
        avg = sum / len(prices)
    print (avg)
avg = average_price(stock_list)
