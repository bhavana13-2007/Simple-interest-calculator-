principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the annual interest rate (in %): "))
time = float(input("Enter the time (in years): "))
simple_interest = (principal * rate * time) / 100

total_amount = principal + simple_interest

print(f"\n--- Results ---")
print(f"Interest Earned: {simple_interest:.2f}")
print(f"Total Value: {total_amount:.2f}")
