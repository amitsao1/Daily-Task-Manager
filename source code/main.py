
import json
import os
from datetime import datetime

FILE_NAME = "tasks.txt"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def generate_task_id(tasks):
    return "T" + str(max([int(t["id"][1:]) for t in tasks], default=100) + 1)


def add_task(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return

    priority = input("Enter priority (High/Medium/Low): ").strip().title()
    if priority not in ["High", "Medium", "Low"]:
        print("Invalid priority.")
        return

    due_date = input("Enter due date (YYYY-MM-DD): ").strip()
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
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
    print("Task added successfully!")


def view_by_priority(tasks):
    order = {"High": 1, "Medium": 2, "Low": 3}

    if not tasks:
        print("No tasks available.")
        return

    for task in sorted(tasks, key=lambda t: order[t["priority"]]):
        print(task["id"], "|", task["title"], "|", task["priority"],
              "|", task["due_date"], "|", task["status"])


def show_pending(tasks):
    pending_tasks = [t for t in tasks if t["status"] == "Pending"]

    if not pending_tasks:
        print("No pending tasks. You are all caught up!")
        return

    for task in pending_tasks:
        print(task["id"], "|", task["title"], "|", task["priority"],
              "|", task["due_date"], "| Pending")


def complete_task(tasks):
    task_id = input("Enter task ID: ").strip().upper()

    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "Complete":
                print("Task is already complete.")
                return

            task["status"] = "Complete"
            save_tasks(tasks)
            print("Task", task_id, "marked as done.")
            print("Pending tasks:", sum(t["status"] == "Pending" for t in tasks))
            return

    print("Task", task_id, "not found.")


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


if __name__ == "__main__":
    main()
