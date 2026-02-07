"""
To-Do List Application (CLI) - Python
Storage: Python list
Features: Add / View / Delete / Quit
Includes: input validation + try/except/else/finally error handling
"""

from typing import List


def print_header() -> None:
    print("\n" + "=" * 45)
    print("   ✅ Welcome to the Python To-Do App!")
    print("=" * 45)


def show_menu() -> None:
    print("\nMain Menu")
    print("1) Add a task")
    print("2) View tasks")
    print("3) Delete a task")
    print("4) Quit")


def get_menu_choice() -> int:
    """
    Safely get a menu choice as an integer.
    Uses try/except/else/finally to demonstrate error handling.
    """
    while True:
        try:
            raw = input("\nChoose an option (1-4): ").strip()
            choice = int(raw)  # may raise ValueError
        except ValueError:
            print("❌ Invalid input. Please enter a number from 1 to 4.")
        else:
            if choice in (1, 2, 3, 4):
                return choice
            print("❌ That option doesn't exist. Please choose 1, 2, 3, or 4.")
        finally:
            # Keeping this simple: it's here to satisfy the requirement and show the structure.
            # (No noisy output, but the block exists and runs every loop.)
            pass


def add_task(tasks: List[str]) -> None:
    """
    Add a non-empty task to the list.
    """
    while True:
        task = input("Enter a task to add: ").strip()
        if task:
            tasks.append(task)
            print(f"✅ Added: {task}")
            return
        print("❌ Task cannot be empty. Please type something.")


def view_tasks(tasks: List[str]) -> None:
    """
    Display tasks or alert if there are no tasks.
    Demonstrates try/except/else/finally with a controlled error.
    """
    try:
        if not tasks:
            raise LookupError("No tasks to view.")  # controlled error for requirement
    except LookupError:
        print("📭 No tasks to view. Your list is empty.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
    finally:
        # Could be used for cleanup/logging; included to meet requirement.
        pass


def delete_task(tasks: List[str]) -> None:
    """
    Delete a task by its displayed number.
    Handles invalid input, empty list, and non-existent task numbers.
    """
    try:
        if not tasks:
            raise LookupError("No tasks exist to delete.")

        # Show tasks first to help the user pick
        print("\nTasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

        raw = input("Enter the task number to delete: ").strip()
        task_num = int(raw)  # may raise ValueError

        if task_num < 1 or task_num > len(tasks):
            raise IndexError("Task number out of range.")

    except ValueError:
        print("❌ Invalid input. Please enter a valid task number (an integer).")
    except LookupError:
        print("📭 No tasks to delete. Your list is empty.")
    except IndexError:
        print("❌ That task doesn't exist. Please choose a valid task number.")
    else:
        removed = tasks.pop(task_num - 1)
        print(f"🗑️ Deleted: {removed}")
    finally:
        # Included to demonstrate finally running every time.
        pass


def run_app() -> None:
    """
    Main program loop.
    """
    tasks: List[str] = []
    print_header()

    while True:
        show_menu()
        choice = get_menu_choice()

        if choice == 1:
            add_task(tasks)
        elif choice == 2:
            view_tasks(tasks)
        elif choice == 3:
            delete_task(tasks)
        elif choice == 4:
            print("\n👋 Goodbye! Thanks for using the To-Do App.\n")
            break


if __name__ == "__main__":
    run_app()
