
import json
import os
from datetime import datetime

FILE_NAME = "tasks.txt"


# Load tasks from the file
def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


# Save tasks to the file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Generate unique task ID
def generate_task_id(tasks):
    numbers = []

    for task in tasks:
        numbers.append(int(task["id"][1:]))

    next_id = max(numbers, default=100) + 1
    return "T" + str(next_id)


# Add a new task
def add_task(tasks):
    title = input("Enter task title: ").strip()

    if title == "":
        print("Task title cannot be empty.")
        return

    priority = input("Enter priority (High/Medium/Low): ").strip().title()

    if priority not in ["High", "Medium", "Low"]:
        print("Invalid priority. Enter High, Medium or Low.")
        return

    due_date = input("Enter due date (YYYY-MM-DD): ").strip()

    try:
        date = datetime.strptime(due_date, "%Y-%m-%d")

        if date.strftime("%Y-%m-%d") != due_date:
            raise ValueError

    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return

    task = {
        "id": generate_task_id(tasks),
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks(tasks)

    print("\nTask added.")
    print(
        task["id"], "|",
        title, "|",
        priority, "|",
        due_date, "| Pending"
    )


# View tasks by priority
def view_by_priority(tasks):
    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    sorted_tasks = sorted(
        tasks,
        key=lambda task: priority_order[task["priority"]]
    )

    if not sorted_tasks:
        print("No tasks available.")
        return

    print("\n--- TASKS BY PRIORITY ---")

    for task in sorted_tasks:
        print(
            task["id"], "|",
            task["title"], "|",
            task["priority"], "|",
            task["due_date"], "|",
            task["status"]
        )


# Show pending tasks
def show_pending(tasks):
    pending_tasks = []

    for task in tasks:
        if task["status"] == "Pending":
            pending_tasks.append(task)

    if not pending_tasks:
        print("No pending tasks. You are all caught up!")
        return

    print("\n--- PENDING TASKS ---")

    for task in pending_tasks:
        print(
            task["id"], "|",
            task["title"], "|",
            task["priority"], "|",
            task["due_date"], "| Pending"
        )


# Mark a task as complete
def complete_task(tasks):
    task_id = input("Enter task ID: ").strip().upper()

    for task in tasks:
        if task["id"] == task_id:

            if task["status"] == "Complete":
                print("Task is already complete.")
                return

            task["status"] = "Complete"
            save_tasks(tasks)

            pending_count = 0

            for item in tasks:
                if item["status"] == "Pending":
                    pending_count += 1

            print("Task", task_id, "marked as done.")
            print("Pending tasks:", pending_count)
            return

    print("Task", task_id, "not found.")


# Main menu
def main():
    tasks = load_tasks()

    while True:
        print("\n==============================")
        print("       DAILY TASK MANAGER")
        print("==============================")
        print("1. Add Task")
        print("2. View by Priority")
        print("3. Show Pending Tasks")
        print("4. Complete a Task")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_by_priority(tasks)

        elif choice == "3":
            show_pending(tasks)

        elif choice == "4":
            complete_task(tasks)

        elif choice == "5":
            print("Thank you for using Daily Task Manager!")
            break

        else:
            print("Invalid choice. Please enter 1 to 5.")


# Start the program
if __name__ == "__main__":
    main()
