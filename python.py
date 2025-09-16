import os

# Define the name of the file where tasks will be stored
TODO_FILE = "todo.txt"

def load_tasks():
    """
    Loads tasks from the to-do file.
    Handles FileNotFoundError if the file doesn't exist.
    """
    try:
        with open(TODO_FILE, "r") as file:
            # Read each line, striping leading/trailing whitespace and newline characters
            tasks = [line.strip() for line in file.readlines()]
        print(f"Loaded {len(tasks)} tasks from {TODO_FILE}")
        return tasks
    except FileNotFoundError:
        print("To-do list file not found. A new one will be created.")
        # If the file doesn't exist, return an empty list
        return []

def save_tasks(tasks):
    """
    Saves the list of tasks back to the to-do file.
    """
    with open(TODO_FILE, "w") as file:
        for task in tasks:
            # Write each task on a new line
            file.write(task + "\n")
    print("Tasks saved successfully.")

def view_tasks(tasks):
    """
    Displays all tasks in the list.
    """
    if not tasks:
        print("Your to-do list is empty.")
    else:
        print("\n--- YOUR TO-DO LIST ---")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        print("-----------------------")

def add_task(tasks):
    """
    Prompts the user for a new task and adds it to the list.
    """
    new_task = input("Enter the new task: ")
    if new_task:
        tasks.append(new_task)
        print(f"Task '{new_task}' added.")
    else:
        print("Task cannot be empty.")

def delete_task(tasks):
    """
    Deletes a task from the list based on its number.
    Handles ValueError and IndexError for invalid input.
    """
    if not tasks:
        print("Your to-do list is empty. No tasks to delete.")
        return

    view_tasks(tasks)  # Show the user the current list with numbers
    try:
        task_number = int(input("Enter the number of the task to delete: "))
        # Check if the number is within a valid range (1 to list size)
        if 1 <= task_number <= len(tasks):
            # The list is 0-indexed, so we subtract 1 from the user's input
            deleted_task = tasks.pop(task_number - 1)
            print(f"Task '{deleted_task}' deleted.")
        else:
            print("Invalid task number. Please enter a number from the list.")
    except ValueError:
        print("Invalid input. Please enter a number.")
    except IndexError:
        # This is unlikely with the check above, but good practice to include
        print("Invalid task number. Please enter a number from the list.")

def main():
    """
    Main function to run the to-do list application.
    """
    tasks = load_tasks()

    while True:
        print("\n--- MENU ---")
        print("1. View to-do list")
        print("2. Add a new task")
        print("3. Delete a task")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
            save_tasks(tasks)  # Save the list after adding a task
        elif choice == '3':
            delete_task(tasks)
            save_tasks(tasks)  # Save the list after deleting a task
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a number from 1 to 4.")

if __name__ == "__main__":
    main()