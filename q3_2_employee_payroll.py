# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return "Employee"

    def display_info(self):
        return (f"{self.emp_id:<7}{self.name:<18}{self.department:<14}"
                f"{self.role():<10}{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):  # method overriding
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def role(self):
        return "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def role(self):
        return "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        return self.base_salary * factor

    def role(self):
        return "Intern"


staff = [
    FullTimeEmployee("E101", "Dr. Anita Rao", "CSE", 60000, 20, 10, bonus=5000),
    FullTimeEmployee("E102", "Prof. Vikram Sen", "ECE", 55000, 20, 10, bonus=3000),
    PartTimeEmployee("E201", "Rohit Verma", "Maths", 800, 80),
    PartTimeEmployee("E202", "Neha Singh", "English", 650, 64),
    Intern("E301", "Ayesha Khan", "CSE", 12000, 92),
    Intern("E302", "Karan Mehta", "Admin", 10000, 75),
]

print("=" * 61)
print("           MONTHLY PAYROLL REPORT (Polymorphic)")
print("=" * 61)
print(f"{'ID':<7}{'Name':<18}{'Dept':<14}{'Type':<10}{'Salary':>12}")
print("-" * 61)
total = 0
for emp in staff:  # polymorphism: same call, different behaviour
    print(emp.display_info())
    total += emp.calculate_salary()
print("-" * 61)
print(f"{'TOTAL MONTHLY EXPENDITURE':<49}{total:>12,.2f}")
print("=" * 61)
