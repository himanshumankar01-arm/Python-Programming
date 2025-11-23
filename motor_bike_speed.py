# Input
speed = float(input("Enter the maximum speed of the bike (km/h): "))
distance = float(input("Enter the distance to travel (km): "))

# Calculate time
if speed > 0:
    time = distance / speed
    print(f"Average time taken to travel {distance:.2f} km at speed {speed:.2f} km/h = {time:.2f} hours")
else:
    print("Speed must be greater than 0!")
