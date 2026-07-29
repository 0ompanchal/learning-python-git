tasks = []

while True:
    print("1. Add New Task")
    print("2. Update Task")
    print("3. Delete Task")
    print("4. View Tasks")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your new task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        task = input("Enter the task to update: ")
        found = False

        for i in range(len(tasks)):
            if tasks[i] == task:
                new_task = input("Enter the new task: ")
                tasks[i] = new_task
                print("Task updated successfully!")
                found = True
                break

        if not found:
            print("Task not found!")

    elif choice == "3":
        task = input("Enter the task to delete: ")
        found = False

        for i in range(len(tasks)):
            if tasks[i] == task:
                tasks.pop(i)
                print("Task deleted successfully!")
                found = True
                break

        if not found:
            print("Task not found!")

    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    elif choice == "5":
        print("Thank you for using the To-Do List!")
        break

    
    else:
        print("Invalid choice! Please try again.")

