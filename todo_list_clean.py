def display_menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Remove a task")
    print("4. Exit")
    print("============================")


def add_task(my_tasks):
    task = input("Enter the task you want to add: ").strip()
    if task:
        my_tasks.append(task)
        print(f"'{task}' has been added to your list.")
    else:
        print("Task cannot be empty. Please try again.")


def view_tasks(my_tasks):
    if not my_tasks:
        print("Your to-do list is empty!")
        return

    print("\n--- YOUR TASKS ---")
    for index, task in enumerate(my_tasks, start=1):
        print(f"{index}. {task}")
    print("------------------")


def remove_task(my_tasks):
    view_tasks(my_tasks)
    if not my_tasks:
        return

    try:
        choice = int(input("Enter the task number to remove: "))
        if 1 <= choice <= len(my_tasks):
            removed = my_tasks.pop(choice - 1)
            print(f"'{removed}' has been removed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    my_tasks = []

    while True:
        display_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_task(my_tasks)
        elif choice == "2":
            view_tasks(my_tasks)
        elif choice == "3":
            remove_task(my_tasks)
        elif choice == "4":
            print("Goodbye! Keep coding.")
            break
        else:
            print("Invalid option. Please choose 1-4.")


if __name__ == "__main__":
    main()
