#TODO Program written in python
#Import items
import os
import pickle
from datetime import datetime

#initialise an empty list to store our todo items
todos = []
#Define the file name
TODO_FILE = 'todos.pkl'
#Define a class to represent each todo item
class Todo():
    def __init__(self, title, created_at, is_completed=False):
        self.title = title
        self.created_at = created_at
        self.is_completed = is_completed

#Function to save todos to pickle file 
def save_to_file():
    with open(TODO_FILE, "wb") as file:
        pickle.dump(todos, file)

#Function to read todos from pickle file
def read_from_file():
    global todos
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "rb") as file:
            todos = pickle.load(file)

#function to add a new todo item
def add_todo():
    #Prompt user to enter command
    title = input("Type your todo: ")
    #format the time into readable string
    created_at = datetime.now().strftime("%d/%h %H:%M")
    #create the  todo object
    todo = Todo(title, created_at)
    #append each todo item to the todos list
    todos.append(todo)
    #We will write code to save to the pickle file
    save_to_file()

#function to print all todos
def print_all_todos():
    print("+----+-------------------------------------+--------------+---------------+")
    print("| ID |            Todo Title               | Created at   |  Completed    |")
    print("+----+-------------------------------------+--------------+---------------+")

    #iterate through and print each todo item
    for i, todo in enumerate(todos):
        print(f"| {i + 1:2} | {todo.title:35} | {todo.created_at:12} | {'✅' if todo.is_completed else '❌':^11} |")
    print("+----+-------------------------------------+--------------+---------------+")

#function to mark the todo as complete
def mark_as_complete():
    print_all_todos()
    try:
        #prompt the user to enter the ID of the todo
        todo_id = int(input("Enter the ID of the todo: ")) -1
        todos[todo_id].is_completed = True;
        save_to_file()
    except IndexError:
        print("Invalid Todo ID")
    except ValueError:
        print("Invalid input")

def delete_todo():
    print_all_todos()
    try:
        todo_id = int(input("Enter the ID of the todo: ")) -1
        del todos[todo_id]
        #save to pickle file
        save_to_file()
    except IndexError:
        print("Invalid Todo ID")
    except ValueError:
        print("Invalid input")

def show_options():
    while True:
        user_choice = input("Type 'A' to add, 'D' to delete, 'C' to mark complete, or 'Q' to quit: ").upper()
        if user_choice == "A":
            add_todo()
        elif user_choice == 'D':
            delete_todo()
        elif user_choice == 'C':
            mark_as_complete()
        elif user_choice == 'Q':
            print('Thank you for using task master! Have a great day')
        print_all_todos()

#Function to check if this is the first time you're using the app
def is_this_your_first_time():
    if os.path.exists(TODO_FILE):
        read_from_file()
        print_all_todos()
    else:
        print("Welcome to Taskmaster!")
        add_todo()
        print_all_todos()

if __name__ == "__main__":
    #clearing the console
    os.system('cls' if os.name == 'nt' else "clear")
    print("\033[32;1m")
    is_this_your_first_time()
    show_options()