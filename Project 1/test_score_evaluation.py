#!/usr/bin/env python3

# display a welcome message
print("Welcome to the Test Score Evaluation System!")
print()

def get_grade(score):
    grade = ""
    if score >= 90 and score <= 100:
        grade = "A"
    elif score >= 80 and score < 90:
        grade = "B"
    elif score >= 70 and score < 80:
        grade = "C"
    elif score >= 60 and score < 70:
        grade = "D"
    elif score < 60:
        grade = "F"

    return grade

    
def cal_average(class_score, class_num_test):
    return class_score / class_num_test

# move global variable to main() as local variable, otherwise need to add global keyword to each variables.

# Main function
def main():
    # initialize variables
    score = 0
    class_score = 0
    class_num_test = 0
    score_total = 0
    average_score = 0
    choice = "y"
    while choice.lower() == "y":
        num_students = int(input("Enter the number of students: "))
        if num_students <= 0:
            print("Number of students should be greater than 0")


        for i in range(num_students):
            score_total = 0
            print(f"\nStudent {i + 1}:")
            num_scores = int(input("Enter the number of test scores for this student: "))
        

            for j in range(num_scores):
                score = int(input(f"Enter score {j + 1} (0 to 100): "))
                grade = get_grade(score)    
                print(f"Score: {score}, grade: {grade}")
                score_total += score
                class_score += score
                class_num_test += 1

            # average for student i
            ave_student = round(score_total / num_scores, 2)
            print(f"Average score for student {i + 1}: {ave_student}")
            
                    
        # calculate class average score
        average_score = cal_average(class_score, class_num_test)
        print(f"\nClass average Score:",round(average_score, 2))

        choice = input("Would you like to evaluate another class? (y/n):")

    print()
    print("Bye!")

if __name__ == "__main__":
    main()

