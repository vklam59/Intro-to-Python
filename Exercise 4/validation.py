#!/usr/bin/env python3

print("Welcome to the Future Value Calculator")

def get_float(entry, min, max):
    while True:
        num = float(input(entry))
        if num > min and num <= max:
            return num
        else:
            print("Entry must be greater than", min ,"and less than or equal to", max)
            
def get_int(entry, min, max):
    while True:
        num = int(input(entry))
        if num > min and num <= max:
            return num
        else:
            print("Entry must be greater than", min ,"and less than or equal to", max)

       
def main():
    choice = "y"
    while choice.lower() == "y":
        # get input from the user
        monthly_investment = get_float("Enter monthly investment:\t",0,1000)            
        yearly_interest_rate = get_float("Enter yearly interest rate:\t",0,15)
        years = get_int("Enter number of years:\t\t",0,50)


        # see if the user wants to continue
        choice = input("Continue? (y/n): ")
        print()

    print("Bye!")
    
if __name__ == "__main__":
    main()
