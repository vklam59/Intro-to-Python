import csv
import sys

FILENAME = "inventory-test.csv"

def exit_program():
    print("Terminating program.")
    sys.exit()

def read_items():
    try:
        items = []
        with open(FILENAME, newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                items.append(row)
        return items
    #except OSError:
    #    print("File found - error reading file")
    except OSError:
        return []
    except Exception as e:
        print(type(e), e)
        exit_program()

def write_items(items):
    try:
        with open(FILENAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(items)
        #raise BlockingIOError("Write error.")
    except OSError:
        exit_program()
    except Exception as e:
        print(type(e), e)
        exit_program()
    

def list_items(items):
    for i, item in enumerate(items, start=1):
        print(f"{i}. {item[0]} ({item[1]})")
    print()
    
def add_item(items):
    name = input("Name: ")
    while True:
        try:
            price = float(input("Price: ")) 
            if price > 0:
                break
            else:
                print("Enter a value greater than 0.")
        except ValueError:
            print("Not a valid integer.")
    item = [name, price]
    items.append(item)
    write_items(items)
    print(f"{name} was added.\n")

def delete_item(items):
    while True:
        try:
            number = int(input("Number: "))
        except ValueError:
            print("Invalid integer. Please try again.")
            continue
        if number < 1 or number > len(items):
            print("There is no item with that number. Please try again.")
        else:
            break
    item = items.pop(number - 1)
    write_items(items)
    print(f"{item[0]} was deleted.\n")

def display_menu():
    print("The Inventory program")
    print()
    print("COMMAND MENU")
    print("list - List all items")
    print("add -  Add a item")
    print("del -  Delete a item")
    print("exit - Exit program")
    print()    

def main():
    display_menu()
    items = read_items()
    while True:        
        command = input("Command: ")
        if command.lower() == "list":
            list_items(items)
        elif command.lower() == "add":
            add_item(items)
        elif command.lower() == "del":
            delete_item(items)
        elif command.lower() == "exit":
            break
        else:
            print("Not a valid command. Please try again.\n")
    print("Bye!")

if __name__ == "__main__":
    main()
