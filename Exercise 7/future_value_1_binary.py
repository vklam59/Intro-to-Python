#!/usr/bin/env python3
import pickle

FILENAME = "investments.bin"

def write_investments(investments):
    with open(FILENAME, "wb") as file:
        pickle.dump(investments, file)

def read_investments():
    investments = []
    with open(FILENAME, "rb") as file:
        investments = pickle.load(file)
    return investments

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

def main():
    investments = []
    choice = "y"
    while choice.lower() == "y":
        # get input from the user
        monthly_investment = float(input("Enter monthly investment:\t"))
        yearly_interest_rate = float(input("Enter yearly interest rate:\t"))
        years = int(input("Enter number of years:\t\t"))

        # get and display future value
        future_value = calculate_future_value(
            monthly_investment, yearly_interest_rate, years)

        investments.append([monthly_investment,yearly_interest_rate,years,future_value])
        
        print(f"Future value:\t\t\t{round(future_value, 2)}")
        print()

        # see if the user wants to continue
        choice = input("Continue? (y/n): ")
        print()

    write_investments(investments)
    read_investments()
    print("Bye!")
    
if __name__ == "__main__":
    main()
