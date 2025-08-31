import json
import os


def show_menu():
    print("=== TODO LIST MENU ===")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")

def view_tasks(tasks):
    if not tasks:
        print("You dont have any task yet:( ")
    for i in tasks:
        print(i["tittle"],i["status"])
    

def add_task(listings):
    inputs = input("Input Your Task: ")
    todo = {"tittle": inputs, "status": "PENDING"}
    listings.append(todo)
    enumerate(listings, start= 1)
   
    


def mark_done(tasks):
    number = int(input("Enter the number you've completed"))
    view_tasks
    try:
        tasks[number]["ststus"] = "Done"
    except IndexError:
        print("The Number you want to change from does not exist")
    except ValueError:
        print("You Entered an invalid value")

def delete_task(items):
    number = int(input("Enter the number to be deleted: "))
    try:
        removed_item = items.pop(number)
        print(f"Removed:{removed_item}")
    except IndexError:
        print("The Number you want to change from does not exist")
    except ValueError:
         print("You Entered an invalid value")

def main():
    tasks = []
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done()
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            exit()
        else:
            print("print Invalid Entry:(")

if __name__ == "__main__":
    main()
