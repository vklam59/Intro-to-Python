#!/usr/bin/env python3

print("Welcome to the Future Value Calculator")

import validation as val

       
def calculate_future_value(monthly_investment, yearly_interest, years):
    # convert yearly values to monthly values
    monthly_interest_rate = yearly_interest / 12 / 100
    months = years * 12

    # calculate future value
    future_value = 0.0
    for i in range(months):
        future_value += monthly_investment
        monthly_interest = future_value * monthly_interest_rate
        future_value += monthly_interest

    return future_value

def calculate_simple_interest(principal, interest_rate, time):
    for j in range(time):
        simple_interest = principal * (interest_rate/100) * time

    return simple_interest


def main():
    # Display Menu
    valid = True
    while valid == True:
        print("Financial Calculator Options",
        "\n1. Future Value Calculation",
        "\n2. Simple Interest Calculation",
        "\n3. Quit")
        option = input("Choose an option (1-3):")

    
        # Option 1: Calculate Future Value
        if option == '1':
            # get input from the user
            monthly_investment = val.get_float("Enter monthly investment:\t",0,1000)            
            yearly_interest_rate = val.get_float("Enter yearly interest rate:\t",0,15)
            years = val.get_int("Enter number of years:\t\t",0,50)
                
            # get and display future value
            future_value = calculate_future_value(
            monthly_investment, yearly_interest_rate, years)

            print(f"Future value:\t\t\t{round(future_value, 2)}")
            print()
     
        
        # Option 2: Calculate Simple Interest
        elif option == '2':
            # get input from the user
            principal = val.get_float("Enter principal amount:\t",0,10000)            
            interest_rate = val.get_float("Enter annual interest rate:\t",0,100)
            time = val.get_int("Enter time period (in years):\t\t",0,50)
                
            # get and display future value
            simple_interest = calculate_simple_interest(principal, interest_rate, time)

            print(f"Simple Interest:\t\t\t{round(simple_interest, 2)}")
            print()

        # Option 3: Quit
        elif option == '3':
            print("Goodbye!")
            valid = False

# Run the main function    
if __name__ == "__main__":
    main()
