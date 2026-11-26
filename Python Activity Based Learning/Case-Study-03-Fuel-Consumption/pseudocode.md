# Pseudocode

```text
START

INPUT journey_distance
INPUT number_of_vehicles
INPUT reserve_percentage

vehicles = EMPTY LIST

FOR each vehicle:

    INPUT vehicle_name
    INPUT mileage
    INPUT fuel_price
    INPUT tank_capacity

    journey_fuel = journey_distance / mileage

    reserve_fuel =
        journey_fuel * reserve_percentage / 100

    total_fuel = journey_fuel + reserve_fuel

    IF total_fuel <= tank_capacity:

        journey_cost = total_fuel * fuel_price

        feasible = TRUE

    ELSE:

        journey_cost = 0
        feasible = FALSE

    STORE vehicle details in vehicles

END FOR

lowest_cost = NONE

FOR each vehicle in vehicles:

    IF vehicle is feasible:

        IF lowest_cost is NONE OR
           vehicle cost < lowest_cost:

            lowest_cost = vehicle cost
            best_vehicle = vehicle name

    END IF

END FOR

DISPLAY vehicle comparison

IF lowest_cost is NONE:
    DISPLAY "No feasible vehicle found"
ELSE:
    DISPLAY best_vehicle
    DISPLAY lowest_cost

STOP
```