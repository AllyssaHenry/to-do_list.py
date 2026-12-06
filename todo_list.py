"""A small, menu-driven To-Do List application."""

import json
from pathlib import Path


TASK_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Load saved tasks, or start with an empty list for a new application."""
    if not TASK_FILE.exists():
        return []

    try:
        with TASK_FILE.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
    except json.JSONDecodeError as error:
        raise SystemExit(
            f"Could not read {TASK_FILE.name}: the task data is not valid JSON."
        ) from error

    if not isinstance(tasks, list):
        raise SystemExit(f"Could not read {TASK_FILE.name}: expected a list of tasks.")

    for task_number, task in enumerate(tasks, start=1):
        if (
            not isinstance(task, dict)
            or not isinstance(task.get("title"), str)
            or not isinstance(task.get("completed"), bool)
        ):
            raise SystemExit(
                f"Could not read {TASK_FILE.name}: task {task_number} has invalid data."
            )

    return tasks


def save_tasks(tasks):
    """Save tasks beside the application so they persist between runs."""
    with TASK_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)
        file.write("\n")


def display_menu(tasks):
    """Print the available actions and current task summary."""
    completed = sum(task["completed"] for task in tasks)
    active = len(tasks) - completed

    print("\n" + "=" * 48)
    print("                 TO-DO LIST")
    print("=" * 48)
    print(f"You have {active} active task(s) and {completed} completed task(s).")
    print("\n1. Add a task")
    print("2. View all tasks")
    print("3. Edit a task")
    print("4. Mark a task as complete")
    print("5. Delete a task")
    print("6. Exit")


def view_tasks(tasks):
    """Display every task with its completion status."""
    print("\n--- Your tasks ---")
    if not tasks:
        print("Your list is empty. Add a task to get started!")
        return

    for task_number, task in enumerate(tasks, start=1):
        status = "x" if task["completed"] else " "
        print(f"{task_number}. [{status}] {task['title']}")


def add_task(tasks):
    """Ask for a task title and add it to the saved list."""
    title = input("\nWhat would you like to do? ").strip()
    if not title:
        print("A task needs a name. Nothing was added.")
        return

    tasks.append({"title": title, "completed": False})
    save_tasks(tasks)
    print(f'Added: "{title}"')


def select_task(tasks, prompt):
    """Return a selected task index, or None if selection is cancelled."""
    if not tasks:
        print("There are no tasks to select yet.")
        return None

    view_tasks(tasks)
    selection = input(f"\n{prompt} (or 0 to cancel): ").strip()
    if selection == "0":
        print("No changes made.")
        return None

    try:
        task_number = int(selection)
    except ValueError:
        print("Please enter a task number from the list.")
        return None

    if task_number < 1 or task_number > len(tasks):
        print(f"Choose a number between 1 and {len(tasks)}.")
        return None

    return task_number - 1


def edit_task(tasks):
    """Edit the title of one selected task."""
    task_index = select_task(tasks, "Which task would you like to edit?")
    if task_index is None:
        return

    old_title = tasks[task_index]["title"]
    new_title = input("Enter the updated task (or press Enter to cancel): ").strip()
    if not new_title:
        print("Task was not changed.")
        return

    tasks[task_index]["title"] = new_title
    save_tasks(tasks)
    print(f'Updated "{old_title}" to "{new_title}".')


def mark_task_complete(tasks):
    """Mark one selected task as completed."""
    task_index = select_task(tasks, "Which task did you finish?")
    if task_index is None:
        return

    task = tasks[task_index]
    if task["completed"]:
        print("That task is already complete.")
        return

    task["completed"] = True
    save_tasks(tasks)
    print(f'Nice work! "{task["title"]}" is complete.')


def delete_task(tasks):
    """Delete one selected task after confirming the action."""
    task_index = select_task(tasks, "Which task would you like to delete?")
    if task_index is None:
        return

    task = tasks[task_index]
    confirmation = input(f'Delete "{task["title"]}"? (y/n): ').strip().lower()
    if confirmation not in ("y", "yes"):
        print("Task kept. No changes made.")
        return

    deleted_task = tasks.pop(task_index)
    save_tasks(tasks)
    print(f'Deleted: "{deleted_task["title"]}"')


def main():
    """Run the interactive To-Do List menu."""
    tasks = load_tasks()
    actions = {
        "1": add_task,
        "2": view_tasks,
        "3": edit_task,
        "4": mark_task_complete,
        "5": delete_task,
    }

    print("Welcome! Let's make your day a little more organized.")
    while True:
        display_menu(tasks)
        choice = input("\nChoose an option (1-6): ").strip()

        if choice == "6":
            print("Your tasks are saved. See you next time!")
            return

        action = actions.get(choice)
        if action is None:
            print("Please choose an option from 1 to 6.")
            continue

        action(tasks)


if __name__ == "__main__":
    main()
