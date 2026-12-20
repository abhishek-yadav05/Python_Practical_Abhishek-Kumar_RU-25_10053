# Name: Abhishek Kumar
# Roll Number: RU-25-10053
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

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<12}{self.department:<12}"
                f"{type(self).__name__:<20}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 90 else self.attendance_pct / 100
        return self.base_salary * factor


def main():
    staff = [
        FullTimeEmployee(101, "Anita", "CS", 60000, 20, 10, 5000),
        FullTimeEmployee(102, "Rahul", "Maths", 55000, 20, 10, 3000),
        PartTimeEmployee(201, "Sneha", "Physics", 800, 80),
        PartTimeEmployee(202, "Vikram", "CS", 750, 65),
        Intern(301, "Pooja", "CS", 12000, 95),
        Intern(302, "Karan", "Maths", 10000, 72),
    ]

    print("=" * 66)
    print(f"{'MONTHLY PAYROLL REPORT':^66}")
    print("=" * 66)
    print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<20}{'Salary':>14}")
    print("-" * 66)
    total = 0
    for emp in staff:                              # polymorphic call
        salary = emp.calculate_salary()
        total += salary
        print(f"{emp.display_info()}{salary:>14,.2f}")
    print("-" * 66)
    print(f"{'TOTAL EXPENDITURE':<50}{total:>16,.2f}")


if __name__ == "__main__":
    main()