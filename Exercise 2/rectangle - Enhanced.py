#!/usr/bin/env python3

# display a welcome message
print("The Area and Perimeter Program")
print()

# get input from the user
length= float(input("Please enter the length:\t"))
width = float(input("Please enter the width:\t\t"))

# calculate area and perimeter
area = length * width
perimeter = (2 * length) + (2 * width)
diagonal_length = (length**2 + width**2)**(1/2) 
area = round(area, 2)
perimeter = round(perimeter, 2)
diagonal_length = round(diagonal_length, 2)
            
# format and display the result
print()
print(f"Area = {area}")
print(f"Perimeter = {perimeter}")
print(f"Diagonal length = {diagonal_length}")
print()
print("Bye!")


