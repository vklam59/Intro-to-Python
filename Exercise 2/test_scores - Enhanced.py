#!/usr/bin/env python3

# display a welcome message
print("The Test Scores program")
print()
print("Enter 3 test scores")
print("======================")

# get scores from the user
total_score = 0       # initialize the variable for accumulating scores
score1 = int(input("Enter test score: "))
score2 = int(input("Enter test score: "))
score3 = int(input("Enter test score: "))
total_score = score1 + score2 + score3

# calculate percentage
percentage = total_score / 300 * 100

# calculate contribution
contribution_score1 = round(score1 / total_score * 100, 1)
contribution_score2 = round(score2 / total_score * 100, 1)
contribution_score3 = round(score3 / total_score * 100, 1)

# calculate average score
average_score = round(total_score / 3)
             
# format and display the result
print("======================")
print("Your Scores:", score1,score2,score3,
    "\nTotal Score:  ", total_score,
      "\nAverage Score:", average_score,
      "\nPercentage:", percentage,"%",
      "\nContribution of Score 1:", contribution_score1,"%",
      "\nContribution of Score 2:", contribution_score2,"%",
      "\nContribution of Score 3:", contribution_score3,"%",)
print()
print("Bye!")


