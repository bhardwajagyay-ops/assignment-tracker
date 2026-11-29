import pickle
from datetime import date

SAVE_FILE = "assignments.pkl"

def load_assignments():
    try:
        with open(SAVE_FILE, "rb") as file:
            return pickle.load(file)
    except FileNotFoundError:
        return []

def save_assignments():
    with open(SAVE_FILE, "wb") as file:
        pickle.dump(assignments, file)

def display_assignments():
    if len(assignments) == 0:
        print("No assignments found.")
    else:
        assignments.sort(key = lambda assignment: assignment["due_date"])

        print("\n===== Assignments =====")

        for index, assignment in enumerate(assignments, start = 1):
            print(f"{index}. {assignment['name']} | {assignment['class']} | Due: {assignment['due_date']}")

def deadline_warnings():
    today = date.today()

    for assignment in assignments:
        days_remaining = (assignment["due_date"] - today).days
        warning_message = ""

        if days_remaining < 0:
            warning_message = f"OVERDUE by {abs(days_remaining)} day(s)!"
        
        elif days_remaining == 0:
            warning_message = "Due TODAY!"
        
        elif days_remaining == 1:
            warning_message = "Due TOMORROW!"
        
        elif days_remaining <= 2:
            warning_message = f"Due in 2 days!"
        
        if warning_message != "":
            print(f"WARNING: Assignment '{assignment['name']}' | {assignment['class']} | Due: {assignment['due_date']} | {warning_message}")

def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()

        if value != "":
            return value

        print("Input cannot be empty. Please try again.")

assignments = load_assignments()
deadline_warnings()

while True:
    print("\n===== Assignment Tracker =====")
    print("1. Add assignment")
    print("2. View assignments")
    print("3. Mark assignment as finished")
    print("4. Quit")    

    choice = input("Enter your choice: ")
    if choice == "1":
        name = get_non_empty_input("Enter assignment name: ")
        class_name = get_non_empty_input("Enter class name: ")
        while True:
            due_date_input = get_non_empty_input("Enter due date (YYYY-MM-DD): ")
            try:
                due_date = date.fromisoformat(due_date_input)
                break
            except ValueError:
                print("Invalid date. Please enter a valid date in YYYY-MM-DD format.")

        assignment = {
            "name": name,
            "class": class_name,
            "due_date": due_date,            
        }
        assignments.append(assignment)
        save_assignments()
        print("Assignment added successfully!")

    elif choice == "2":
        display_assignments()
    elif choice == "3":
        if len(assignments) == 0:
            print("No assignments found.")
        else:
            display_assignments()

            while True:
                try:
                    finished_number = int(input("Enter the number of the assignment to be marked as finished: "))

                    if 1 <= finished_number <= len(assignments):
                        break

                    print("Invalid assignment number. Please try again.")

                except ValueError:
                    print("Please enter a valid integer.")

            finished_index = finished_number - 1
            finished_assignment = assignments.pop(finished_index)
            save_assignments()

            print(f"Assignment '{finished_assignment['name']}' marked as finished!")
    elif choice == "4":
        print("Goodbye!")
        break    
    else:
        print("Invalid choice. Please try again.")