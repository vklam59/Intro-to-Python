#!/usr/bin/env python3

def display_grid(grid):
    for row in grid:
        print(" | ".join(row))
        print("_" * 9)

def check_for_winner(grid):
    # check rows
    if grid[0][0] == grid[0][1] and grid[0][1] == grid[0][2] and grid[0][0] != '':
        return grid[0][0]
    elif grid[1][0] == grid[1][1] and grid[1][1] == grid[1][2] and grid[1][0] != '':
        return grid[1][0]
    elif grid[2][0] == grid[2][1] and grid[2][1] == grid[2][2] and grid[2][0] != '':
        return grid[2][0]
    # check columns 
    elif grid[0][0] == grid[1][0] and grid[1][0] == grid[2][0] and grid[0][0] != '':
        return grid[0][0]
    elif grid[0][1] == grid[1][1] and grid[1][1] == grid[2][1] and grid[0][1] != '':
        return grid[0][1]
    elif grid[0][2] == grid[1][2] and grid[1][2] == grid[2][2] and grid[0][2] != '':
        return grid[0][2]
    # check diagonals
    elif grid[0][0] == grid[1][1] and grid[1][1] == grid[2][2] and grid[0][0] != '': 
        return grid[0][0]
    elif grid[0][2] == grid[1][1] and grid[1][1] == grid[2][0] and grid[0][2] != '':
        return grid[0][2]
    else:
        return ''

def take_turn(grid, player):
    while True:
        player_input = int(input("Please enter a number from 1 to 9: "))
        if player_input == 1:
            grid[0][0] = player
            break
        elif player_input == 2:
            grid[0][1] = player
            break
        elif player_input == 3:
            grid[0][2] = player
            break
        elif player_input == 4:
            grid[1][0] = player
            break
        elif player_input == 5:
            grid[1][1] = player
            break
        elif player_input == 6:
            grid[1][2] = player
            break
        elif player_input == 7:
            grid[2][0] = player
            break
        elif player_input == 8:
            grid[2][1] = player
            break
        elif player_input == 9:
            grid[2][2] = player
            break
        else:
            continue
        
    display_grid(grid)
    return check_for_winner(grid)


def play_game(grid):
   players = ['X','O']
   turn = 0
   while True:
        winner = take_turn(grid,players[turn])
        if winner == 'X':
           print("Player X wins!!!")
           break
        elif winner == 'O':
           print("Player O wins!!!")
           break
        else:
            if grid[0][0] != '' and grid[0][1] != '' and grid[0][2] != '' and grid[1][0] != '' and grid[1][1] != '' and grid[1][2] != ''and grid[2][0] != '' and grid[2][1] != '' and grid[2][2] != '':
               print("It is draw.")
               break
        turn = 1 if turn == 0 else 0 
            

       
    
def main():
    while True:
        grid = [['', '', ''], ['', '', ''],['', '', '']]
        display_grid(grid)
        play_game(grid)
        choice = input("Do you want to play again? y/n: ")
        if choice != 'y':
            print("Thanks for playing Tic Tac Toe!")
            break




if __name__ == "__main__":
    main()
