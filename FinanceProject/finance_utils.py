# Level 1 (Basic): Finance Utilities Module
# Create finance_utils.py with these functions, each with a one-line docstring:
# •simple_interest(principal, rate, years)
# •compound_interest(principal, rate, years, times_per_year=1) returning the final 
# amount (formula: A = P x (1 + R / (100 x n)) ^ (n x T))
# •brokerage(trade_value, rate=0.1, minimum=20) where rate is a percentage
# Create main.py that imports these functions,
# asks the user for inputs and prints the results with 2 decimal places.
# Check:
# •Simple interest for 100000, 8%, 3 years is 24000.00.
# •Compound amount for 100000, 8%, 3 years, yearly is 125971.20, and quarterly (times_per_year=4) is 126824.18.
# •Brokerage for trade value 15000 is 20.00 (minimum applies), and for 50000 it is 50.00.


def simple_interest(principal, rate, years):
    return (principal*rate*years)/100


def compound_interest(principal, rate, years, times_per_year=1):
    
    return principal * (1 + rate / (100 * times_per_year)) ** (times_per_year * years)

def brokerage(trade_value, rate=0.1, minimum=20):
    return max(trade_value * rate / 100, minimum)

