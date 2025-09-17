#!/usr/bin/env python3

def list(movie_list):
    if len(movie_list) == 0:
        print("There are no movies in the list.\n")
        return
    else:
        for i, movie in enumerate(movie_list, start=1):
            print(f"{i}. {movie[0]} ({movie[1]}) @ {movie[2]}")
        print()

def add(movie_list):
    name = input("Name: ")
    year = input("Year: ")
    price = input("Price: ")
    movie = [name, year, price]
    movie_list.append(movie)
    print(f"{movie[0]} was added.\n")
    
def delete(movie_list):
    number = int(input("Number: "))
    if number < 1 or number > len(movie_list):
        print("Invalid movie number.\n")
    else:
        movie = movie_list.pop(number-1)
        print(f"{movie[0]} was deleted.\n")
        
def find(movie_list):
    year = int(input("Year: "))    
    for movie in movie_list:
        if movie[1] == year:
            print(f"{movie[0]} was released in {movie[1]}")
    print()

def update_movie(movie_list):
    number = int(input("Enter a number of the entry you want to modify: "))
    if number < 0 or number >= len(movie_list):
        print("Invalid number.")
    else:
        name = input("Name: ")
        year = input("Year: ")
        price = input("Price: ")
        movie_list [number] = [name, year, price]

def search(movie_list):
    min_price = float(input("Enter a minimum price: "))
    max_price = float(input("Enter a maximum price: "))
    match = False
    for i, movie in enumerate(movie_list, start=1):
        if min_price <= float(movie[2]) <= max_price:
            print(f"{i}. {movie[0]} ({movie[1]}) @ {movie[2]}")
            match = True
        if not match:
            print("No movies found within the given price range.")
    
def display_menu():
    print("COMMAND MENU")
    print("list - List all movies")
    print("add -  Add a movie")
    print("del -  Delete a movie")
    print("find - Find movies by year")
    print("search - Search movies whose prices fall within given range")
    print("exit - Exit program")
    print()
    
def main():
    movie_list = [["Monty Python and the Holy Grail", 1975,9.95],
                  ["On the Waterfront", 1954, 5.59],
                  ["Cat on a Hot Tin Roof", 1958, 7.95]]
    
    display_menu()
    
    while True:        
        command = input("Command: ")
        if command.lower() == "list":
            list(movie_list)
        elif command.lower() == "add":
            add(movie_list)
        elif command.lower() == "del":
            delete(movie_list)
        elif command.lower() == "find":
            find(movie_list)
        elif command.lower() == "update":
            update_movie(movie_list)
        elif command.lower() == "search":
            search(movie_list)
        elif command.lower() == "exit":
            break
        else:
            print("Not a valid command. Please try again.\n")
    print("Bye!")

if __name__ == "__main__":
    main()
