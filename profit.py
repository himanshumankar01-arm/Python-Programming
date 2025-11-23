# Input
A = float(input("Enter capital invested by Partner A: "))
B = float(input("Enter capital invested by Partner B: "))
C = float(input("Enter capital invested by Partner C: "))
D = float(input("Enter capital invested by Partner D: "))

total_profit = float(input("Enter total profit: "))

# Calculate
total_capital = A + B + C + D

share_A = (A / total_capital) * total_profit
share_B = (B / total_capital) * total_profit
share_C = (C / total_capital) * total_profit
share_D = (D / total_capital) * total_profit

# Output
print("\nProfit Distribution:")
print(f"Partner A: {share_A:.2f}")
print(f"Partner B: {share_B:.2f}")
print(f"Partner C: {share_C:.2f}")
print(f"Partner D: {share_D:.2f}")
