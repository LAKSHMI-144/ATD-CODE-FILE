
# Initialize an empty list to store all tasks
tasks = []

# --- 1. Define Core Functions ---

def add_task(task_name):
    """Adds a new task to the list."""
    tasks.append(task_name)
    print(f"\nSUCCESS: Task '{task_name}' added.")

def view_tasks():
    """Displays all current tasks with their index number."""
    if not tasks:
        print("\nYour To-Do list is currently empty.")
        return

    print("\n--- Your To-Do List ---")
    # enumerate() is used to get both the index (i) and the task (t)
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")
    print("-------------------------")

def remove_task(task_index):
    """Removes a task based on its index number."""
    # Check if the index is valid
    if 1 <= task_index <= len(tasks):
        # Python lists use 0-based indexing, so we subtract 1
        removed_task = tasks.pop(task_index - 1)
        print(f"\nSUCCESS: Task '{removed_task}' removed.")
    else:
        print("\nERROR: Invalid task number. Please view the list and try again.")

# --- 2. Main Logic and Menu Loop ---

def todo_menu():
    while True:
        print("\n===== To-Do List Menu =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            task = input("Enter the new task: ")
            add_task(task)
        
        elif choice == '2':
            view_tasks()
            
        elif choice == '3':
            view_tasks()
            if tasks: # Only proceed if the list is not empty
                try:
                    # Get the task number to remove
                    task_num = int(input("Enter the number of the task to remove: "))
                    remove_task(task_num)
                except ValueError:
                    print("\nERROR: Invalid input. Please enter a number.")
            
        elif choice == '4':
            print("Exiting To-Do List. Goodbye!")
            break
            
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")

# Start the application
if __name__ == "__main__":
    todo_menu()