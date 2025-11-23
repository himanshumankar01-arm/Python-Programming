# Input
speed = float(input("Enter the maximum speed of the bike (km/h): "))
distance = float(input("Enter the distance to travel (km): "))
mileage = float(input("Enter the average mileage of the bike (km per litre): "))

# Calculate
if speed > 0 and mileage > 0:
    time = distance / speed
    fuel = distance / mileage

    print(f"\nTo travel {distance:.2f} km at {speed:.2f} km/h:")
    print(f"➡ Average time taken = {time:.2f} hours")
    print(f"➡ Fuel required = {fuel:.2f} litres")
else:
    print("Speed and mileage must be greater than 0!")
