class TaskManager:

    def __init__(self):
        self.tasks = []

    def add_task(self):
        title = input("Enter title: ")
        description = input("Enter description: ")

        task = {
            "title": title,
            "description": description
        }

        self.tasks.append(task)
        print("Task added successfully!\n")


    def view_tasks(self):
        if len(self.tasks) == 0:
            print("No tasks available.\n")

        else:
            print("\nYour Tasks:")
            count = 1

            for task in self.tasks:
                print(f"{count}. {task['title']}")
                print(f"Description: {task['description']}")
                count += 1
            print()


    def delete_task(self):

        if len(self.tasks) == 0:
            print("No tasks to delete.\n")
            return

        self.view_tasks()

        number = int(input("Enter task number to delete: "))

        if number >= 1 and number <= len(self.tasks):
            removed = self.tasks.pop(number-1)
            print(f"Task '{removed['title']}' deleted successfully!\n")

        else:
            print("Invalid task number.\n")


manager = TaskManager()

while True:
    print("===== Task Tracker =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        manager.add_task()

    elif choice == "2":
        manager.view_tasks()

    elif choice == "3":
        manager.delete_task()

    elif choice == "4":
        print("Exiting Task Tracker. Bye!")
        break

    else:
        print("Invalid choice. Try again.\n")