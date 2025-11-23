# Read input
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

# Logic based on algorithm
if a > b:
    if a > c:
        print(f"{a} is the greatest")
    else:
        print(f"{c} is the greatest")
elif b > a:
    if b > c:
        print(f"{b} is the greatest")
    else:
        print(f"{c} is the greatest")
else:
    # Handles case when a == b
    if a > c:
        print(f"{a} is the greatest")
    elif c > a:
        print(f"{c} is the greatest")
    else:
        print(f"All numbers are equal: {a}")
