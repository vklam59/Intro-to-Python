#!/usr/bin/env python3

import csv

# a file in the current directory
FILENAME = "trips.csv"

def write_trips(trips):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(trips) 

def read_trips():
    trips = []
    try:
        with open(FILENAME, newline="") as file:
            raise OSError("OSError")
            reader = csv.reader(file)
            for row in reader:
                trips.append(row)
    except FileNotFoundError:
        print(f"No existing {FILENAME} file found. Starting with an empty list.")
    except Exception as e:
        print(type(e), e)
    return trips

def get_miles_driven():
    while True:
        try:
            miles_driven = float(input("Enter miles driven:\t"))
            if miles_driven <= 0:                    
                print("Entry must be greater than zero. Please try again.\n")
            else:
                return miles_driven
        except ValueError:
            print("Must be a valid number")
          
def get_gallons_used():
    while True:
        try:
            gallons_used = float(input("Enter gallons of gas:\t"))
            if gallons_used <= 0:                    
                print("Entry must be greater than zero. Please try again.\n")
            else:
                return gallons_used
        except ValueError:
            print("Must be a valid number")
        
def list_trips(trips):
    print("Distance\tGallons\t\tMPG")
    try:
        for i in range(0, len(trips)):
            trip = trips[i]
            print(f"{trip[0]}\t\t{trip[1]}\t\t{trip[2]}")
        print()
    except TypeError as e:
        print(f"TypeError: {e}")
    

def main():
    # display a welcome message
    print("The Miles Per Gallon program")
    print()

    trips = read_trips()
    list_trips(trips)
    
    more = "y"
    while more.lower() == "y":
        miles_driven = get_miles_driven()
        gallons_used = get_gallons_used()
                                 
        mpg = round(miles_driven / gallons_used, 2)
            
        print(f"Miles Per Gallon:\t{mpg}")
        print()

        trip = [miles_driven, gallons_used, mpg]
        trips.append(trip)
        write_trips(trips)

        list_trips(trips)
        
        more = input("More entries? (y or n): ")
    
    print("Bye!")

if __name__ == "__main__":
    main()

