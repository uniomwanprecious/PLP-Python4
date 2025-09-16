# PLP-Python4
PLP week 4 assignment
# Simple Command-Line To-Do List

This is a simple, console-based to-do list application written in Python. It allows users to manage their daily tasks by storing them in a text file.

## Features

* **View Tasks:** Display all tasks in the list.
* **Add Tasks:** Add a new task to the list.
* **Delete Tasks:** Remove a task from the list by its number.
* **Persistent Storage:** All tasks are saved to a file (`todo.txt`) and are loaded automatically the next time the program runs.
* **Error Handling:** Gracefully handles a missing to-do file and invalid user input.

## How to Run the Application

1.  Make sure you have Python installed on your system.
2.  Save the code as a Python file (e.g., `todo_list.py`).
3.  Open your terminal or command prompt.
4.  Navigate to the directory where you saved the file.
5.  Run the application using the following command:

    ```bash
    python todo_list.py
    ```

## File Structure

The application will automatically create a file named `todo.txt` in the same directory where the script is run. This file will store your to-do items, with each task on a new line.

## Example Usage

When you run the script, a menu will appear: