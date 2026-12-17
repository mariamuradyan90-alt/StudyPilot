from datetime import date
from pathlib import Path
import csv


def main():
    """Display the menu and handle user choices."""
    print("---------------------")
    print("     STUDY PILOT     ")
    print("Your Study Assistant")
    print("---------------------")

    while True:
        print()
        print("1. Add a new assignment")
        print("2. View all assignments")
        print("3. View deadlines")
        print("4. Complete an assignment")
        print("5. Delete an assignment")
        print("6. View statistics")
        print("7. Exit")
        print()

        choice = input("Choose an option: ").strip()
        print()

        if choice == "1":
            add()
        elif choice == "2":
            view()
        elif choice == "3":
            deadlines()
        elif choice == "4":
            complete()
        elif choice == "5":
            delete()
        elif choice == "6":
            stats()
        elif choice == "7":
            break
        else:
            print("Invalid input. Please select a number from 1-7.")


def add():
    """Add a new assignment."""
    tasks = load()

    name = input("Enter assignment name: ").strip()
    subject = input("Enter subject: ").strip()
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()

    # Check that the assignment name and subject are not empty.
    if not name or not subject:
        print("Invalid input.")
        return

    # Check whether the entered date is valid.
    try:
        date.fromisoformat(due_date)
    except ValueError:
        print("Invalid date.")
        return

    task = {
        "name": name,
        "subject": subject,
        "due_date": due_date,
        "completed": "No"
    }

    tasks.append(task)
    save(tasks)
    print("You have successfully added a new task!")


def view():
    """Display all assignments."""
    tasks = load()

    print("YOUR TASKS")
    print("----------------------")

    # Check whether the assignment list is empty.
    if not tasks:
        print("You don't have any tasks yet.")
        return

    for task in tasks:
        print(task["name"])
        print("Subject:", task["subject"])
        print("Due date:", task["due_date"])
        print("Completed:", task["completed"])
        print()

    print("----------------------")


def deadlines():
    """Display overdue and upcoming assignments."""
    tasks = load()

    if not tasks:
        print("You don't have any tasks yet.")
        return

    print("ASSIGNMENT DEADLINES")
    print("-----------------------")
    print()

    today = date.today()
    overdue_tasks = []
    upcoming_tasks = []

    # Separate unfinished assignments into overdue and upcoming tasks.
    for task in tasks:
        due_date = date.fromisoformat(task["due_date"])

        if due_date < today and task["completed"] == "No":
            overdue_tasks.append(task)

        elif due_date >= today and task["completed"] == "No":
            upcoming_tasks.append(task)

    print("Overdue assignments")

    if not overdue_tasks:
        print("You have no overdue assignments.")

    for task in overdue_tasks:
        print()
        print(task["name"])
        print("Subject:", task["subject"])
        print("Due date:", task["due_date"])
        print("Status: Overdue")

    print()
    print("Upcoming assignments")

    if not upcoming_tasks:
        print("You have no upcoming assignments.")

    for task in upcoming_tasks:
        print()
        print(task["name"])
        print("Subject:", task["subject"])
        print("Due date:", task["due_date"])
        print("Status: Upcoming")


def complete():
    """Mark an assignment as completed."""
    tasks = load()

    if not tasks:
        print("You don't have any tasks yet.")
        return

    print("Choose an assignment to complete!")
    print()

    # Display assignments with numbered options.
    for number, task in enumerate(tasks, start=1):
        print(f"{number}.{task['name']}")

    choice = input("Enter the number of the assignment you completed: ").strip()

    # Validate the user's choice.
    if not choice.isdecimal() or not (1 <= int(choice) <= len(tasks)):
        print("Invalid input.")
        return

    index = int(choice) - 1

    # Prevent an assignment from being completed twice.
    if tasks[index]["completed"] != "No":
        print("The assignment is already completed.")
        return

    tasks[index]["completed"] = "Yes"
    save(tasks)
    print("Assignment marked as completed!")


def delete():
    """Delete an assignment."""
    tasks = load()

    if not tasks:
        print("You don't have any tasks yet.")
        return

    print("Choose which assignment to delete.")

    # Display assignments with numbered options.
    for number, task in enumerate(tasks, start=1):
        print(f"{number}.{task['name']}")

    choice = input("Enter the number of the assignment you want to delete: ").strip()

    # Validate the user's choice.
    if not choice.isdecimal() or not (1 <= int(choice) <= len(tasks)):
        print("Invalid input.")
        return

    index = int(choice) - 1
    tasks.pop(index)
    save(tasks)

    print("You have deleted an assignment")


def stats():
    """Display assignment statistics."""
    print("STUDY STATISTICS")
    print("------------------")
    print()

    tasks = load()

    if not tasks:
        print("You don't have any tasks yet.")
    else:
        total = len(tasks)
        print("Total tasks:", total)

        completed = 0
        pending = 0

        # Count completed and pending assignments.
        for task in tasks:
            if task["completed"] == "Yes":
                completed += 1
            else:
                pending += 1

        print("Completed tasks:", completed)
        print("Pending tasks:", pending)


def load(filename="data/information.csv"):
    """Load assignments from the CSV file."""
    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

    # Return an empty list if the file does not exist yet.
    except FileNotFoundError:
        return []


def save(tasks, filename="data/information.csv"):
    """Save assignments to the CSV file."""

    # Create the folder automatically if it does not exist.
    Path(filename).parent.mkdir(parents=True, exist_ok=True)

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "subject", "due_date", "completed"]
        )

        writer.writeheader()
        writer.writerows(tasks)


if __name__ == "__main__":
    main()
