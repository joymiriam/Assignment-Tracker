# A simple console-based student assignment tracker 1

assignments = []  # List to store assignments

def add_assignment():
    subject = input("Enter subject: ")
    title = input("Enter assignment title: ")
    due_date = input("Enter due date (e.g. 2025-08-10): ")
    
    assignment = {
        "subject": subject,
        "title": title,
        "due_date": due_date,
        "completed": False
    }
    assignments.append(assignment)
    print("Assignment added successfully!\n")

def view_assignments():
    if not assignments:
        print("No assignments found.\n")
        return
    
    print("Your Assignments:")
    for index, a in enumerate(assignments, start=1):
        status = "Done" if a["completed"] else "Pending"
        print(f"{index}. {a['subject']} - {a['title']} (Due: {a['due_date']}) [{status}]")
    print()

def mark_completed():
    view_assignments()
    if not assignments:
        return
    
    try:
        choice = int(input("Enter the assignment number to mark as completed: "))
        if 1 <= choice <= len(assignments):
            assignments[choice - 1]["completed"] = True
            print("Assignment marked as completed!\n")
        else:
            print("Invalid choice.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def menu():
    while True:
        print("=== Student Assignment Tracker ===")
        print("1. Add Assignment")
        print("2. View Assignments")
        print("3. Mark Assignment as Completed")
        print("4. Exit")
        
        choice = input("Enter your choice: ")
        print()
        
        if choice == "1":
            add_assignment()
        elif choice == "2":
            view_assignments()
        elif choice == "3":
            mark_completed()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

# Run the menu
menu()
