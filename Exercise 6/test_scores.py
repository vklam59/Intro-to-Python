#!/usr/bin/env python3


def display_welcome():
    print("The Test Scores program")
    print("Enter 'x' to exit")
    print("")

def get_scores():
    score_list = []
    
    while True:
        score = input("Enter test score: ")
        if score == "x":
            return score_list
        else:
            score = int(score)
            if score >= 0 and score <= 100:
                score_list.append(score)
            else:
                print("Test score must be from 0 through 100. " +
                      "Score discarded. Try again.")
            

def process_scores(score_list):
    choice = "y"
    while choice.lower() == "y":
        score_total = 0
        for score in score_list:
            score_total += score
        
        # calculate average score
        average = score_total / len(score_list)

        #calculate low score
        low_score = min(score_list)
        #calculate high score
        high_score = max(score_list)
        #calculate range
        range = max(score_list) - min(score_list)

        #calculate standard deviation
        for x in score_list:
            stdev = (sum([((x - average) ** 2)]) / len(score_list)) ** 0.5
        
        #calculate median score    
        median_index = len(score_list) // 2
        if len(score_list) % 2 == 1:  # odd
            median_score = score_list[median_index]
        else:                     # even
            middle1 = score_list[median_index]
            middle2 = score_list[median_index-1]
            median_score = (middle1 + middle2)/2
                    
        # format and display the result
        print()
        print("Total:       ", score_total)
        print("Number of Scores:  ", len(score_list))
        print("Average Score:     ", average)
        print("Low Score:     ", low_score)
        print("High Score:     ", high_score)
        print("Median Score:     ", median_score)
        print("Range:     ", range)
        print("Standard deviation:     ", stdev)
        

        choice = input("Continue to enter a set of scores? (y/n)")
    
def main():
    display_welcome()
    score_list = get_scores()
    process_scores(score_list)
    print("")
    print("Bye!")

# if started as the main module, call the main function
if __name__ == "__main__":
    main()


