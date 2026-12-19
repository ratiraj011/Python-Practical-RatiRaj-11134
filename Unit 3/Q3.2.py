# NAME : RATI RAJ
# ERP ID : RU-25-11134
# UNIT : 03
# QUESTION NO : 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


# Subclass 1: Full-Time Employee
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        super().display_info()
        print("Employee Type: Full-Time")
        print("HRA:", self.hra)
        print("DA:", self.da)
        print("Bonus:", self.bonus)


# Subclass 2: Part-Time Employee
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print("Employee Type: Part-Time")
        print("Hourly Rate:", self.hourly_rate)
        print("Hours Worked:", self.hours_worked)


# Subclass 3: Intern
class Intern(Employee):
    def __init__(self, emp_id, name, department,
                 fixed_stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.fixed_stipend = fixed_stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.fixed_stipend * self.attendance_factor

    def display_info(self):
        super().display_info()
        print("Employee Type: Intern")
        print("Fixed Stipend:", self.fixed_stipend)
        print("Attendance Factor:", self.attendance_factor)


# Creating mixed employee objects
employees = [
    FullTimeEmployee(101, "Aman", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee(102, "Riya", "HR", 250, 80),
    Intern(103, "Karan", "Development", 12000, 0.90),
    FullTimeEmployee(104, "Neha", "Finance", 40000, 6000, 4000, 3000),
    Intern(105, "Priya", "IT", 10000, 0.80)
]


# Polymorphic Monthly Payroll Report
def generate_payroll_report(employee_list):
    total_expenditure = 0

    print("\n" + "=" * 75)
    print("                 MONTHLY EMPLOYEE PAYROLL REPORT")
    print("=" * 75)

    print(f"{'ID':<8}{'Name':<12}{'Department':<15}"
          f"{'Type':<15}{'Salary':>12}")
    print("-" * 75)

    for emp in employee_list:
        salary = emp.calculate_salary()
        total_expenditure += salary

        if isinstance(emp, FullTimeEmployee):
            emp_type = "Full-Time"
        elif isinstance(emp, PartTimeEmployee):
            emp_type = "Part-Time"
        else:
            emp_type = "Intern"

        print(f"{emp.emp_id:<8}{emp.name:<12}"
              f"{emp.department:<15}{emp_type:<15}"
              f"{salary:>12.2f}")

    print("-" * 75)
    print(f"{'Total Monthly Expenditure:':<50}"
          f"Rs. {total_expenditure:>12.2f}")
    print("=" * 75)


# Display employee details
print("EMPLOYEE DETAILS")

for emp in employees:
    print("\n------------------------------")
    emp.display_info()
    print("Calculated Salary: Rs.", emp.calculate_salary())

# Generate final payroll report
generate_payroll_report(employees)