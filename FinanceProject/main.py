from finance_utils import simple_interest, compound_interest 


principal = float(input("enter principal"))
rate = float(input("enter rate"))
years = int(input("enter years"))

si = simple_interest(principal, rate, years)
ci = compound_interest(principal, rate, years)
ci_quarterly = compound_interest(principal, rate, years, 4)

print("\nSimple Interest:", f"{si:.2f}")
print("Compound Amount (Yearly):", f"{ci:.2f}")
print("Compound Amount (Quarterly):", f"{ci_quarterly:.2f}")

trade_value = float(input("\nEnter trade value: "))
brokerage_amount = brokerage(trade_value)

print("Brokerage:", f"{brokerage_amount:.2f}")

