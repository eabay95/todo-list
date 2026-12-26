from storage import load_tasks, save_tasks


def display_menu():
    print("\n--- TO-DO LIST ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Edit task")
    print("5. Delete task")
    print("6. Exit")


def display_tasks(todo):
    tasks = todo.list_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "✓" if task.completed else " "
        print(f"[{status}] {task.id}. {task.title}")


def main():
    todo = load_tasks()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                title = input("Enter task title: ")
                todo.add_task(title)
                save_tasks(todo)
                print("Task added.")

            elif choice == "2":
                display_tasks(todo)

            elif choice == "3":
                task_id = int(input("Enter task ID: "))
                todo.complete_task(task_id)
                save_tasks(todo)
                print("Task completed.")

            elif choice == "4":
                task_id = int(input("Enter task ID: "))
                title = input("Enter new title: ")
                todo.edit_task(task_id, title)
                save_tasks(todo)
                print("Task updated.")

            elif choice == "5":
                task_id = int(input("Enter task ID: "))
                todo.delete_task(task_id)
                save_tasks(todo)
                print("Task deleted.")

            elif choice == "6":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()