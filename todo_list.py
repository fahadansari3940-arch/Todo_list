import json
import os

DATA_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)

def list_tasks(tasks):
    if not tasks:
        print("\nNo tasks — you're all clear! 🎉\n")
        return
    print("\nYour tasks:")
    for i, t in enumerate(tasks, 1):
        print(f" {i}. {t}")
    print()

def add_task(tasks):
    task = input("Enter the task (or leave blank to cancel): ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print(f"Added: {task}\n")
    else:
        print("No task added.\n")

def remove_task(tasks):
    list_tasks(tasks)
    if not tasks:
        return
    choice = input("Enter task number to remove (or 'c' to cancel): ").strip()
    if choice.lower() == "c":
        print("Canceled.\n")
        return
    if not choice.isdigit():
        print("Please enter a valid number.\n")
        return
    idx = int(choice) - 1
    if 0 <= idx < len(tasks):
        removed = tasks.pop(idx)
        save_tasks(tasks)
        print(f"Removed: {removed}\n")
    else:
        print("Task number out of range.\n")

def show_menu():
    print("=== Simple To-Do List ===")
    print("1. List tasks")
    print("2. Add task")
    print("3. Remove task (mark done)")
    print("4. Exit")

def main():
    tasks = load_tasks()
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            list_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Bye! Your tasks were saved.")
            break
        else:
            print("Invalid choice — try again.\n")

if __name__ == "__main__":
    main()
