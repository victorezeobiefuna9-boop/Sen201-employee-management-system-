employees = {}

def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    position = input("Enter Position: ")

    employees[emp_id] = {
        "name": name,
        "department": department,
        "position": position
    }
    print("Employee added successfully.\n")

def view_employees():
    if not employees:
        print("No employee records found.\n")
        return

    for emp_id, details in employees.items():
        print(f"Employee ID: {emp_id}")
        print(f"Name: {details['name']}")
        print(f"Department: {details['department']}")
        print(f"Position: {details['position']}\n")

def update_employee():
    emp_id = input("Enter Employee ID to update: ")
    if emp_id in employees:
        employees[emp_id]["name"] = input("Enter new name: ")
        employees[emp_id]["department"] = input("Enter new department: ")
        employees[emp_id]["position"] = input("Enter new position: ")
        print("Employee record updated.\n")
    else:
        print("Employee not found.\n")

def delete_employee():
    emp_id = input("Enter Employee ID to delete: ")
    if emp_id in employees:
        del employees[emp_id]
        print("Employee record deleted.\n")
    else:
        print("Employee not found.\n")

def employee_menu():
    while True:
        print("EMPLOYEE RECORD MANAGEMENT SYSTEM")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            print("Exiting Employee System.")
            break
        else:
            print("Invalid choice.\n")

employee_menu()
