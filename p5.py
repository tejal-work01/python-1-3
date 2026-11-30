# 1 Lists (ordered, can change)
# watchlist = ["INFY", "TCS", "WIPRO"]
# watchlist.append("ITC")        # add
# watchlist.remove("TCS")        # remove
# print(len(watchlist))          # count
# print(watchlist[0])            # first item
# print(watchlist[-1])           # last item
# print(sorted(watchlist))       # sorted copy

fruits_list = ["apple", "cherry","banana"]

fruits_list.append('orange')
print (fruits_list)

fruits_list.remove("cherry")
print (fruits_list)

print (len(fruits_list))

print (fruits_list[0])
print (fruits_list[1])
print (fruits_list[-1])


print(sorted(fruits_list))

# 2. Tuples (ordered, cannot change)
# trade = ("INFY", "BUY", 10, 1500)
# symbol, side, quantity, price = trade   # unpacking
# Use a tuple when the data should not be modified.

details = ("tejal","intern", 101, 2026)

name, position, id, year = details

print( "name:", name)
print("position :",position)
print("id is", id)
print("year : ", year)

# 3. Sets (unique items only)
# symbols = {"INFY", "TCS", "INFY"}
# print(symbols)     # INFY appears only once
# 3. Sets (unique items only)
# symbols = {"INFY", "TCS", "INFY"}
# print(symbols)     # INFY appears only once

games = {'cricket', ' football', 'baseball', 'cricket' }

print (games)

for i in games :
    print (i)

if 'cricket' in games : print ("yes")





# 4. Dictionaries (key and value)
# stock = {"symbol": "INFY", "price": 1520.5}
# print(stock["price"])
# stock["quantity"] = 10
# print(stock.get("sector", "Unknown"))   # safe access with default

details = {"name" : "Brad", "age" : 50, "income": 1500.5}

print(details["income"])
details["age"] +=1
print (details.get("name"))
print (details.get("age"))
print (details.keys())
print (details.values())
print (details.items())

print (details['age'] * details['income'])



# 5. List of dictionaries (very common in real projects)
# trades = [
#     {"symbol": "INFY", "side": "BUY", "quantity": 10, "price": 1500},
#     {"symbol": "TCS", "side": "BUY", "quantity": 5, "price": 3800},
# ]
# for t in trades:
#     print(t["symbol"], t["quantity"] * t["price"])

products = [
    { "prod.id" :101 ,"price":20 ,"quant":100} ,
    { "prod.id" :102, "price":30, "quant":110 }

]

print (products[1])

for p in products :
    print (p["prod.id"], p["price"] * p["quant"] + 29)




# 6. Comprehensions (short way to build lists)
# prices = [1500, 1520, 1490]
# with_tax = [p * 1.18 for p in prices]
# expensive = [p for p in prices if p > 1495]
# values = {t["symbol"]: t["quantity"] * t["price"] for t in trades}

prices = [ 100, 200, 500, 550, 430,340]
tax = [ p*1.30 if p > 250 else p*1.18 for p in prices]
 
expensive = [p for p in prices if p>250]
values = {}
print (tax)



# 7. Sorting a list of dictionaries
# sorted_trades = sorted(trades, key=lambda t: t["price"], reverse=True)
# lambda is a small one-line function. Here it tells Python to sort by price.
trades = [
    {"symbol": "INFY", "side": "BUY", "quantity": 10, "price": 1500},
    {"symbol": "TCS", "side": "BUY", "quantity": 5, "price": 3800},
]

sorted_list = sorted(trades, key= lambda t: t["price"], reverse = True)
sorted_list2  = sorted(trades, key= lambda t: t["quantity"], reverse = True)

print (sorted_list)
print (sorted_list2)