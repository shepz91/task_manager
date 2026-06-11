from datetime import date
from data_access import TaskRepository

# Data access
repo = TaskRepository()
CURRENT_USER = "admin"


def add_task():
    """Prompts for input to append a new entry to the database."""
    print("\n--- Assign New Task ---")
    assigned_name = input(
        "What is the name of the user you wish to assign the task to?: "
    )
    task_title = input("What is the title of the new task?: ")
    task_info = input("Please provide a short description of the task: ")
    due_date = input("What date is this task due?: ")
    todays_date = date.today().strftime("%d %b %Y")

    new_task = {
        "assigned_to": assigned_name.strip(),
        "title": task_title.strip(),
        "description": task_info.strip(),
        "due_date": due_date.strip(),
        "date_assigned": todays_date,
        "completed": "No",
    }

    repo.task_list.append(new_task)
    print("New task added to database!\n")


def view_all():
    """Displays all system tasks and processes completion status updates."""
    print("\n--- Complete Task Database ---")

    if not repo.task_list:
        print("No Tasks found.")
        return

    for i, task in enumerate(repo.task_list):
        print(f"Task number:     {i + 1}")
        print(f"Task:            {task['title']}")
        print(f"Assigned to:     {task['assigned_to']}")
        print(f"Date assigned:   {task['date_assigned']}")
        print(f"Due date:        {task['due_date']}")
        print(f"Task complete?:  {task['completed']}")
        print(f"Task description:\n {task['description']}\n")
        print("-" * 40)

    try:
        option = int(input("\nEnter task number to update status (or 0 to return): "))
        if option == 0:
            return

        idx = option - 1

        if 0 <= idx < len(repo.task_list):
            selected_task = repo.task_list[idx]
            print(f"\nYou selected: {selected_task['title']}")

            action = input(
                "Enter 'c' to mark complete or 'n' to mark incomplete: "
            ).lower()
            if action == "c":
                selected_task["completed"] = "Yes"
                print("Task marked as complete!")
            elif action == "n":
                selected_task["completed"] = "No"
                print("Task marked as incomplete!")
            else:
                print("Invalid choice.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def view_mine():
    """Displays only the tasks assigned to the currently logged-in user."""
    print(f"\n--- My Tasks ({CURRENT_USER}) ---")

    my_tasks = [
        t for t in repo.task_list if t["assigned_to"].lower() == CURRENT_USER.lower()
    ]

    if not my_tasks:
        print("You have no tasks assigned to you.")
        return

    for i, task in enumerate(my_tasks):
        print(f"Task number:     {i + 1}")
        print(f"Task:            {task['title']}")
        print(f"Assigned to:     {task['assigned_to']}")
        print(f"Date assigned:   {task['date_assigned']}")
        print(f"Due date:        {task['due_date']}")
        print(f"Task complete?:  {task['completed']}")
        print(f"Task description:\n {task['description']}\n")
        print("-" * 40)


def delete_task():
    """Displays all tasks and deletes a selected task."""
    print("\n--- Delete Task Menu ---")

    if not repo.task_list:
        print("No Tasks to delete.")
        return

    for i, task in enumerate(repo.task_list):
        print(f"[{i + 1}] Title: {task['title']} | Assigned to: {task['assigned_to']}")

    try:
        option = int(
            input(
                "\nEnter the number of the task you want to DELETE (or 0 to cancel): "
            )
        )
        if option == 0:
            return

        idx = option - 1

        if 0 <= idx < len(repo.task_list):
            removed_task = repo.task_list.pop(idx)
            print(f"Success: Task '{removed_task['title']}' was deleted.")
        else:
            print("Invalid task number. Action cancelled.")
    except ValueError:
        print("Please enter a valid number.")


def main_menu():
    """User interface."""
    while True:
        print("\n     TASK MANAGER MENU ")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. View My Tasks")
        print("4. Delete a Task")
        print("5. Exit")

        choice = input("Please select an option (1-5): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_all()
        elif choice == "3":
            view_mine()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid selection. Please try again.")


if __name__ == "__main__":
    main_menu()
