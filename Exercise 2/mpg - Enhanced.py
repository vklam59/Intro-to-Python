#!/usr/bin/env python3

# display a welcome message
print("The Miles Per Gallon program")
print()

# get input from the user
miles_driven = float(input("Enter miles driven:\t\t"))
gallons_used = float(input("Enter gallons of gas used:\t"))
cost_per_gallon = float(input("Enter cost per gallon:\t\t"))
maintenance_cost_per_mile = float(input("Enter maintenance cost per mile:\t"))

# Round those inputs to appropriate
miles_driven = round(miles_driven, 1)
maintenance_cost_per_mile = round(maintenance_cost_per_mile, 2)
gallons_used = round(gallons_used, 1)
cost_per_gallon = round(cost_per_gallon, 1)

# calculate miles per gallon and round it to 1 decimal place
mpg = miles_driven / gallons_used
mpg = round(mpg, 1)

# Calculate the total maintenance cost for the trip.  (miles_driven * maintenance_cost_per_mile).
total_maintenance_cost = miles_driven * maintenance_cost_per_mile
total_maintenance_cost = round(total_maintenance_cost, 1)

# Calculate the total cost for the trip. (total_gas_cost + total_maintenance_cost).
total_gas_cost = gallons_used * cost_per_gallon
total_cost = total_gas_cost + total_maintenance_cost

# Calculate cost per mile.
cost_per_mile = total_gas_cost / miles_driven
cost_per_mile = round(cost_per_mile, 1)
            
# format and display the result
print()
print(f"Miles Per Gallon:\t\t{mpg}")
print()
print(f"Total Gas Cost:\t\t\t{total_gas_cost}")
print()
print(f"Total Maintenance Cost:\t\t{total_maintenance_cost}")
print()
print(f"Cost Per Mile:\t\t\t{cost_per_mile}")
print()
print(f"Total Cost for the Trip:\t{total_cost}")
print()
print("Bye!")
