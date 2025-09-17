#!/usr/bin/env python3
import csv

def write_investments(investments):
    with open("investments_2.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Monthly Investment", "Annual Interest Rate", "Years", "Future Value"])
        writer.writerows(investments)   

    
def read_investments(filename="investments_1.csv"):
    investments = []
    with open("investments_2.csv", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            investments.append(row)
    return investments


def list_investments(investments):
    for i, investment in enumerate(investments, start=1):
        print("\nMonthly Investment  Annual Interest Rate  Years  Future Value")
        print(f"{investment[0]:<20}{investment[1]:<22}{investment[2]:<8}{investment[3]:<15}")
    print()

        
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
    investments = read_investments()
    list_investments(investments)
    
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
        write_investments([[monthly_investment, yearly_interest_rate, years, future_value]])
        read_investments(investments)    
        list_investments(investments)
        
        print(f"Future value:\t\t\t{round(future_value, 2)}")
        print()

        # see if the user wants to continue
        choice = input("Continue? (y/n): ")
        print()

    save_csv_file(investments)

    print("Bye!")
    
if __name__ == "__main__":
    main()
