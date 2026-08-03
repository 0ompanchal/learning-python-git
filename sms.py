students = []

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll = input("Enter Roll No: ")
        name = input("Enter Name: ")
        marks = input("Enter Marks: ")

        students.append({
            "roll": roll,
            "name": name,
            "marks": marks
        })

        print("Student added successfully!")


    elif choice == "3":
        roll = input("Enter Roll No to update: ")

        found = False
        for student in students:
            if student["roll"] == roll:
                student["name"] = input("Enter New Name: ")
                student["marks"] = input("Enter New Marks: ")
                print("Student updated successfully!")
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "4":
        roll = input("Enter Roll No to delete: ")

        found = False
        for student in students:
            if student["roll"] == roll:
                students.remove(student)
                print("Student deleted successfully!")
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")





