import json


def show_menu():
    print(f"{' TO-DO LIST ':=^30}")
    print()
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")


def ask_choice(valid_choices):
    while True:
        input_choice = input("Choose: ")

        if input_choice in valid_choices:
            return input_choice
        else:
            print("Invalid input. Please enter a valid choice.\n")


def ask_task_no(no_of_tasks):
    while True:
        try:
            task_no = int(input("Enter task number: "))

        except ValueError:
            print(
                f"Invalid input. Please enter a no. "
                f"from 1 to {no_of_tasks}.\n"
            )

        else:
            if 1 <= task_no <= no_of_tasks:
                return task_no
            else:
                print(
                    f"Invalid input. Please enter a no. "
                    f"from 1 to {no_of_tasks}.\n"
                )


def print_tasks(tasks):
    if not tasks:
        print("No tasks found.")

    else:
        for indx, task in enumerate(tasks):
            status = "[✓]" if task["completed"] else "[ ]"
            print(f"Task {indx + 1}: {status} {task['name']}")

    print()


def add_task(tasks):
    task = input("Enter task: ")

    tasks.append({
        "name": task,
        "completed": False
    })

    print("Task Added.\n")


def complete_task(tasks):
    if not tasks:
        print("No tasks to complete.\n")

    else:
        print_tasks(tasks)

        task_no = ask_task_no(len(tasks))
        task_index = task_no - 1

        if tasks[task_index]["completed"] == True:
            print("Task is already marked as completed.\n")

        else:
            tasks[task_index]["completed"] = True
            print(
                f"Task '{tasks[task_index]['name']}' "
                f"marked as completed.\n"
            )


def delete_task(tasks):
    if not tasks:
        print("No tasks to delete.\n")

    else:
        print_tasks(tasks)

        task_no = ask_task_no(len(tasks))
        task_index = task_no - 1

        removed_task = tasks.pop(task_index)
        print(
            f"Task '{removed_task['name']}' "
            "removed from To-Do List.\n"
        )


def load_tasks():
    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def main():
    tasks = load_tasks()
    valid_choices = {"1", "2", "3", "4", "5"}

    while True:
        show_menu()
        user_choice = ask_choice(valid_choices)

        print("-" * 30)

        if user_choice == "1":
            print_tasks(tasks)
            input("Press Enter to return to Menu...")

        elif user_choice == "2":
            add_task(tasks)
            save_tasks(tasks)

        elif user_choice == "3":
            complete_task(tasks)
            save_tasks(tasks)

        elif user_choice == "4":
            delete_task(tasks)
            save_tasks(tasks)

        elif user_choice == "5":
            print("Exiting the program...")
            return


if __name__ == "__main__":
    main()
