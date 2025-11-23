# Input
t1 = float(input("Enter temperature of City 1: "))
t2 = float(input("Enter temperature of City 2: "))
t3 = float(input("Enter temperature of City 3: "))

# Find hottest
if t1 >= t2 and t1 >= t3:
    print(f"City 1 is hottest with {t1}°C")
elif t2 >= t1 and t2 >= t3:
    print(f"City 2 is hottest with {t2}°C")
else:
    print(f"City 3 is hottest with {t3}°C")

# Find coolest

if t1 <= t2 and t1 <= t3:
    print(f"City 1 is coolest with {t1}°C")
elif t2 <= t1 and t2 <= t3:
    print(f"City 2 is coolest with {t2}°C")
else:
    print(f"City 3 is coolest with {t3}°C")
