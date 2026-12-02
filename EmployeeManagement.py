class Employee:
    def __init__(self, employee_id, name, department, salary):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):
        print("Employee ID:", self.employee_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)
        print()


class EmployeeManagementSystem:
    def __init__(self):
        self.employeelist = []

    def add_employee(self, employee_id, name, department, salary):
        employee = Employee(employee_id, name, department, salary)
        self.employeelist.append(employee)
        print("Employee added successfully!")

    def display_employees(self):
        if not self.employeelist:
            print("No employee record found")
            return

        for employee in self.employeelist:
            employee.display()

    def find_employee(self, employee_id):
        for employee in self.employeelist:
            if employee.employee_id == employee_id:
                return employee

        return None

    def delete_employee(self, employee_id):
        for employee in self.employeelist:
            if employee.employee_id == employee_id:
                self.employeelist.remove(employee)
                print("Employee deleted successfully!")
                return

        print("Employee not found!")


def main():
    system = EmployeeManagementSystem()

    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. Find Employee")
        print("3. Delete Employee")
        print("4. Display All Employees")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            employee_id = int(input("Enter employee ID: "))
            name = input("Enter employee name: ")
            department = input("Enter department: ")
            salary = int(input("Enter salary: "))

            system.add_employee(employee_id, name, department, salary)

        elif choice == 2:
            employee_id = int(input("Enter employee ID to find: "))

            employee = system.find_employee(employee_id)

            if employee:
                employee.display()
            else:
                print("Employee not found!")

        elif choice == 3:
            employee_id = int(input("Enter employee ID to delete: "))

            system.delete_employee(employee_id)

        elif choice == 4:
            system.display_employees()

        elif choice == 5:
            print("Exiting program...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
