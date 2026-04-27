# ==========================================
# OOP FUNDAMENTALS - CLASSES, OBJECTS, INIT
# ==========================================

# 1. Simplest class
class Student:
    pass


ahmed = Student()
fatima = Student()

print(type(ahmed))
print(type(fatima))
print(isinstance(ahmed, Student))
print(ahmed == fatima)
print()


# 2. Adding attributes directly
class Book:
    pass


book1 = Book()
book1.title = "Python Programming"
book1.author = "Ahmed"
book1.price = 500
book1.pages = 250

book2 = Book()
book2.title = "Clean Code"
book2.author = "Robert Martin"
book2.price = 800
book2.pages = 450

print("Book 1:")
print(book1.title)
print(book1.author)
print(book1.price)
print(book1.pages)

print("\nBook 2:")
print(book2.title)
print(book2.author)
print(book2.price)
print(book2.pages)
print()


# 3. __init__ constructor
class StudentInfo:
    def __init__(self, name, roll, dept, cgpa):
        self.name = name
        self.roll = roll
        self.dept = dept
        self.cgpa = cgpa


s1 = StudentInfo("Ahmed Rahman", 101, "CSE", 3.75)
s2 = StudentInfo("Fatima Begum", 102, "EEE", 3.92)

print(s1.name)
print(s1.roll)
print(s1.dept)
print(s1.cgpa)

print(s2.name)
print(s2.cgpa)
print()


# 4. Instance attributes modifying
s1.cgpa = 3.90
print("Updated CGPA:", s1.cgpa)
print()


# 5. Methods inside class
class StudentProfile:
    def __init__(self, name, roll, dept, cgpa):
        self.name = name
        self.roll = roll
        self.dept = dept
        self.cgpa = cgpa

    def show_info(self):
        print("Student Information")
        print("-------------------")
        print(f"Name : {self.name}")
        print(f"Roll : {self.roll}")
        print(f"Dept : {self.dept}")
        print(f"CGPA : {self.cgpa}")

    def get_status(self):
        if self.cgpa >= 3.5:
            return "Excellent"
        elif self.cgpa >= 2.5:
            return "Good"
        else:
            return "Needs Improvement"


student = StudentProfile("Rahim Uddin", 103, "BBA", 2.85)
student.show_info()
print("Status:", student.get_status())
print()


# 6. Class-based calculator
class Calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def add(self):
        return self.num1 + self.num2

    def subtract(self):
        return self.num1 - self.num2

    def multiply(self):
        return self.num1 * self.num2

    def divide(self):
        if self.num2 == 0:
            return "Cannot divide by zero"
        return self.num1 / self.num2


calc = Calculator(20, 5)

print("Addition:", calc.add())
print("Subtraction:", calc.subtract())
print("Multiplication:", calc.multiply())
print("Division:", calc.divide())
print()


# 7. Bank account class
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} deposited successfully.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdraw amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"{amount} withdrawn successfully.")

    def check_balance(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Current Balance: {self.balance} BDT")


account = BankAccount("Ahmed Rahman", 50000)

account.check_balance()
account.deposit(10000)
account.withdraw(15000)
account.check_balance()
print()


