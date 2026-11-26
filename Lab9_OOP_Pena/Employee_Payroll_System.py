# Employee Payroll System

print("========================================")
print("        EMPLOYEE PAYROLL SYSTEM")
print("========================================")

employees = []

# Input: Number of employees
while True:
    try:
        number_of_employees = int(input("Enter the number of employees: "))

        if number_of_employees >= 1:
            break
        else:
            print("At least one employee is required.")

    except ValueError:
        print("Invalid input! Enter a valid number.")

# Employee Information
for i in range(number_of_employees):
    print(f"\nEnter details for Employee {i + 1}")

    name = input("Employee Name: ").strip()

    while name == "":
        print("Name cannot be empty.")
        name = input("Employee Name: ").strip()

    # Input: Hourly Wage
    while True:
        try:
            hourly_rate = float(input("Hourly Rate: "))

            if hourly_rate >= 0:
                break
            else:
                print("Hourly rate cannot be negative.")

        except ValueError:
            print("Invalid input! Enter a valid amount.")

    # Input: Hours Worked
    while True:
        try:
            hours_worked = float(input("Hours Worked: "))

            if hours_worked >= 0:
                break
            else:
                print("Hours worked cannot be negative.")

        except ValueError:
            print("Invalid input! Enter a valid number.")

    # Salary Calculation
    regular_hours = min(hours_worked, 160)
    overtime_hours = max(hours_worked - 160, 0)

    base_salary = hourly_rate * regular_hours
    overtime_pay = overtime_hours * hourly_rate * 1.5
    total_salary = base_salary + overtime_pay

    employee = {
        "name": name,
        "hours": hours_worked,
        "base_salary": base_salary,
        "overtime_pay": overtime_pay,
        "total_salary": total_salary
    }

    employees.append(employee)

# Display Payroll
print("\n========================================")
print("             PAYROLL REPORT")
print("========================================")

for employee in employees:
    print("\nEmployee Name:", employee["name"])
    print("Total Hours Worked:", employee["hours"])
    print("Base Salary: PHP", format(employee["base_salary"], ".2f"))
    print("Overtime Pay: PHP", format(employee["overtime_pay"], ".2f"))
    print("Total Salary: PHP", format(employee["total_salary"], ".2f"))
    print("----------------------------------------")

print("\nPayroll calculation completed!")