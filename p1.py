# Simple Interest Calculator
 
# Ask the user for principal amount, rate of interest (% per year) and number of years.
# Calculate simple interest using: Simple Interest = (Principal x Rate x Years) / 100.
# Print the interest and the total amount.
# Check: Principal 100000, Rate 8, Years 3 should give interest 24000.00 and total 124000.00.


def sim_int(p_amt, rate, years):
    interest = (rate * p_amt * years) / 100
    total_amt = p_amt + interest

    return interest, total_amt

rate = int(input("enter rate "))
p_amt  = int(input("enter amt "))
years  = int(input("enter years "))


print(sim_int(p_amt, rate, years))
