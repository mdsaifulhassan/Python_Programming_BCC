# Assignment - Employee Management System
class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self._salary = salary

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Salary: {self._salary}")

    def calculate_bonus(self):
        return self._salary * 0.10


class Manager(Employee):
    def __init__(self, name, employee_id, salary, department):
        super().__init__(name, employee_id, salary)
        self.department = department

    def show_info(self):
        print("Manager Information")
        print("-------------------")
        super().show_info()
        print(f"Department: {self.department}")

    def calculate_bonus(self):
        return self._salary * 0.20


class Developer(Employee):
    def __init__(self, name, employee_id, salary, language):
        super().__init__(name, employee_id, salary)
        self.language = language

    def show_info(self):
        print("Developer Information")
        print("---------------------")
        super().show_info()
        print(f"Programming Language: {self.language}")

    def calculate_bonus(self):
        return self._salary * 0.15


employees = [
    Manager("Hasan", "M101", 80000, "IT"),
    Developer("Nadia", "D201", 60000, "Python"),
    Developer("Rahim", "D202", 55000, "JavaScript")
]

for emp in employees:
    emp.show_info()
    print(f"Bonus: {emp.calculate_bonus():.2f}")
    print()

print("OOP Advanced completed successfully!")