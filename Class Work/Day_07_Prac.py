# ==========================================
# DAY 07 - FUNCTIONS
# ==========================================

# 1. Simple function
def say_hello():
    print("Hello, everyone!")
    print("Welcome to Python functions!")


say_hello()
say_hello()
print()


# 2. Function with parameter
def greet_student(name):
    print(f"Good morning, {name}!")
    print(f"Welcome to class, {name}!")


greet_student("Ahmed")
greet_student("Fatima")
print()


# 3. Function with multiple parameters
def introduce(name, age, city):
    print(f"Hi! My name is {name}.")
    print(f"I am {age} years old.")
    print(f"I am from {city}.")
    print()


introduce("Ahmed", 22, "Dhaka")
introduce("Fatima", 20, "Chittagong")


# 4. Function with return value
def add_numbers(a, b):
    return a + b


result = add_numbers(10, 20)
print("Sum:", result)
print()


# 5. Area calculator
def calculate_area(length, width):
    area = length * width
    return area


area = calculate_area(5.5, 3.2)
print(f"Area: {area:.2f}")
print()


# 6. Function with if condition
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


print(check_even_odd(10))
print(check_even_odd(7))
print()


# 7. Default argument
def greet(name="Guest"):
    print(f"Hello, {name}!")


greet("Ahmed")
greet()
print()


# 8. Keyword arguments
def student_info(name, age, dept):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Department: {dept}")


student_info(age=22, dept="CSE", name="Ahmed")
print()


# 9. Function returning multiple values
def get_min_max(numbers):
    return min(numbers), max(numbers)


data = [45, 82, 67, 91, 55, 78]
low, high = get_min_max(data)

print("Minimum:", low)
print("Maximum:", high)
print()


# 10. Lambda function
square = lambda x: x ** 2
print("Square:", square(5))

add = lambda a, b: a + b
print("Add:", add(10, 20))
print()


# 11. Scope example
global_message = "I am global"


def show_scope():
    local_message = "I am local"
    print(global_message)
    print(local_message)


show_scope()
print()


# 12. Global keyword
counter = 0


def increase_counter():
    global counter
    counter += 1


increase_counter()
increase_counter()
print("Counter:", counter)
print()


# 13. Practical Program - Grade Function
def calculate_grade(marks):
    if marks >= 80:
        return "A+"
    elif marks >= 70:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"


marks = float(input("Enter marks: "))
grade = calculate_grade(marks)

print(f"Grade: {grade}")
print()


# 14. Practical Program - Calculator using functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", add(num1, num2))
print("Subtraction:", subtract(num1, num2))
print("Multiplication:", multiply(num1, num2))
print("Division:", divide(num1, num2))
print()


