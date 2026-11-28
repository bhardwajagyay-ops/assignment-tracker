from datetime import date

assignments = []

while True:
    print("\n===== Assignment Tracker =====")
    print("1. Add assignment")
    print("2. View assignments")
    print("3. Remove assignment")
    print("4. Mark assignment as completed")
    print("5. Quit")

    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter assignment name: ")
        class_name = input("Enter class name: ")
        due_date_input = input("Enter due date (YYYY-MM-DD): ")
        due_date = date.fromisoformat(due_date_input)

        assignment = {
            "name": name,
            "class": class_name,
            "due_date": due_date,            
        }
        assignments.append(assignment)
        print("Assignment added successfully!")

        # temporary output for testing
        print(assignments)
    elif choice == "5":
        print("Goodbye!")
        break
    elif choice in ["2", "3", "4"]:
        print("Feature coming soon!")
    else:
        print("Invalid choice. Please try again.")