#!/usr/bin/env python3

import random

# Variable defined 
current_player = 1
turn = 1
score1 = 0
score2 = 0
current_score = 0
turn_over = False
game_over = False
target_score = 0

# Display Game Rules
def display_rules():
    print()
    print("Welcome to the Multiplayer Pig Dice Game!",
    "\nGame Rules:",
    "\n- The first player to reach the target score wins.",
    "\n- Each player takes turns to either roll or hold.",
    "\n- If you roll a 1, you lose all points for that turn.",
    "\n- You can hold to save your points for the turn.")
    print()


# Roll die function
def roll_die():
    global turn,score1, score2, current_score, turn_over, current_player
    die = random.randint(1,6) 
    if die == 1:
        print("Oops! You rolled a 1. No points this turn.")
        current_score = 0 
        turn += 1 
        turn_over = True

        # Switch player when roll die 1
        if current_player == 1:    
            current_player = 2
        else:
            current_player = 1
    else:
        print("Die:", die)
        if current_player == 1:
            score1 += die
        else:
            score2 += die
        current_score += die
        print("Current score this turn:", current_score) 


# Hold turn function
def hold_turn():
    global turn, score1, score2, current_score, turn_over, target_score, game_over, current_player

    # Switch player when roll die 1
    if current_player == 1:    
        print("Player 1 held with", current_score," points")
        print("Player 1 total ", score1," points")
        current_player = 2
    else:
        print("Player 2 held with", current_score," points")
        print("Player 2 total ", score2," points")
        current_player = 1
        
    current_score = 0
    turn_over = True

    if score1 >= target_score:
        game_over = True
        print(f"Congratulations! Player 1 wins with a score of {score1}")
    elif score2 >= target_score:
        game_over = True
        print(f"Congratulations! Player 2 wins with a score of {score2}")
        

# Player takes turn
def take_turn(): 
    global turn_over, current_player, turn
    print("--- TURN", turn," ---")
    print("\nPlayer", current_player,"'s Turn:")

    turn_over = False 
    while not turn_over:
        option = input("Roll or hold? (r/h):")
        if option.lower() == "r":
            roll_die()
        elif option.lower() == "h":
            hold_turn()


# Play game function
def play_game():
    global game_over
    while not game_over:
        take_turn()

    
def main():
    global target_score
    display_rules()
    target_score = int(input("Enter the target score to win the game (e.g., 20, 50, 100):")) 
    play_game()
    
       
# Run the main function    
if __name__ == "__main__":
    main()
