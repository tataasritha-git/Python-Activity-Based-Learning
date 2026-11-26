
print("===== FUEL CONSUMPTION AND ROUTE COMPARISON =====")

distance = float(input("Enter journey distance (km): "))

while distance <= 0:
    print("Distance must be greater than zero.")
    distance = float(input("Enter journey distance (km): "))

number_of_vehicles = int(input("Enter number of vehicles: "))

while number_of_vehicles <= 0:
    print("Enter a valid number of vehicles.")
    number_of_vehicles = int(input("Enter number of vehicles: "))

reserve_percentage = float(
    input("Enter required fuel reserve percentage: ")
)

while reserve_percentage < 0:
    print("Reserve percentage cannot be negative.")
    reserve_percentage = float(
        input("Enter required fuel reserve percentage: ")
    )

vehicles = []

for i in range(number_of_vehicles):

    print("\nVehicle", i + 1)

    name = input("Enter vehicle name: ")

    mileage = float(input("Enter mileage (km/litre): "))

    while mileage <= 0:
        print("Mileage must be greater than zero.")
        mileage = float(input("Enter mileage (km/litre): "))

    fuel_price = float(input("Enter fuel price per litre: "))

    while fuel_price <= 0:
        print("Fuel price must be greater than zero.")
        fuel_price = float(input("Enter fuel price per litre: "))

    tank_capacity = float(input("Enter tank capacity (litres): "))

    while tank_capacity <= 0:
        print("Tank capacity must be greater than zero.")
        tank_capacity = float(input("Enter tank capacity (litres): "))

    journey_fuel = distance / mileage

    reserve_fuel = journey_fuel * reserve_percentage / 100

    total_fuel = journey_fuel + reserve_fuel

    if total_fuel <= tank_capacity:
        feasible = True
        journey_cost = total_fuel * fuel_price
    else:
        feasible = False
        journey_cost = 0

    vehicles.append(
        (name, mileage, fuel_price, tank_capacity,
         journey_fuel, reserve_fuel, total_fuel,
         feasible, journey_cost)
    )

# Display vehicle comparison

print("\n========== VEHICLE COMPARISON ==========")

lowest_cost = None
best_vehicle = ""

for vehicle in vehicles:

    name, mileage, price, capacity, journey_fuel, reserve, total_fuel, feasible, cost = vehicle

    print("\nVehicle:", name)
    print("Journey Fuel:", round(journey_fuel, 2), "litres")
    print("Reserve Fuel:", round(reserve, 2), "litres")
    print("Total Fuel Required:", round(total_fuel, 2), "litres")

    if feasible:

        print("Status: FEASIBLE")
        print("Journey Cost: Rs.", round(cost, 2))

        if lowest_cost is None or cost < lowest_cost:
            lowest_cost = cost
            best_vehicle = name

    else:

        print("Status: NOT FEASIBLE")
        print("Tank capacity is insufficient.")

# Display final result

print("\n========== FINAL RESULT ==========")

if lowest_cost is None:

    print("No feasible vehicle found for this journey.")

else:

    print("Lowest Cost Vehicle:", best_vehicle)
    print("Lowest Journey Cost: Rs.", round(lowest_cost, 2))

print("==================================")
