# Start with watchlist = ["INFY", "TCS", "WIPRO", "HDFCBANK"].
# •Add "ITC" and "RELIANCE" to the list.
# •Remove "WIPRO".
# •Print the total count, the first and last symbols, and the list sorted A to Z.
# •Ask the user for a symbol and print whether it is in the watchlist (use in).
# •Create a set from the list plus a duplicate "INFY" and show that the set removes duplicates.
# Check: After the changes, the list has 5 items: INFY, TCS, HDFCBANK, ITC, RELIANCE.

watchlist = ["INFY", "TCS", "WIPRO", "HDFCBANK"]

watchlist.append("itc")
watchlist.append("reliance")
watchlist.remove("WIPRO")
print(len(watchlist))
print (watchlist)

print ( watchlist[0], watchlist[-1])
p = str(input("enter a symbol"))
if p in watchlist:
    print("yes")
else:
    print ( "no")

sets = set(watchlist)


sets.add("INFY")
print (sets)
print(len(sets))