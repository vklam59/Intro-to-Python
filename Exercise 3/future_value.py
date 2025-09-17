#!/usr/bin/env python3

# display a welcome message
print("Welcome to the Future Value Calculator")
print()

choice = "y"
while choice.lower() == "y":

    # get input from the user
    valid = True
    while valid == True:
        monthly_investment = float(input("Enter monthly investment:\t"))
        if monthly_investment > 0:
            valid = False
        else:
            print("Entry must be greater than 0. Please try again. ")

    valid = True
    while valid == True:
        yearly_interest_rate = float(input("Enter yearly interest rate:\t"))
        if yearly_interest_rate >= 0 and yearly_interest_rate <= 15:
            valid = False
        else:
            print("Entry must be greater than 0 and less than or equal to 15. Please try again.")

    valid = True
    while valid == True:
        years = int(input("Enter number of years:\t\t"))
        if years >= 0 and years <= 50:
            valid = False
        else:
            print("Entry must be greater than 0 and less than or equal to 50. Please try again. ")
    print()

    # convert yearly values to monthly values
    monthly_interest_rate = yearly_interest_rate / 12 / 100
    months = years * 12
    total_contributions = 0
    total_interest_earned = 0
    
    # calculate the future value
    future_value = 0
    for i in range(1, months + 1):
        future_value += monthly_investment
        monthly_interest_amount = future_value * monthly_interest_rate
        future_value += monthly_interest_amount
        total_contributions += monthly_investment * yearly_interest_rate / 12
        total_interest_earned = future_value - total_contributions
        # display the result
        if i % 12 == 0:
           print("Year = ", i // 12, "\nFuture Value = ", round(future_value, 2),
                 "\nTotal Contributions:", round(total_contributions, 2),
                 "\nTotal Interest Earned:", round(total_interest_earned, 2))
           
    
    print()

    # see if the user wants to continue
    choice = input("Continue (y/n)? ")
    print()

print("Thank you for using the Future Value Calculator. Goodbye!")
