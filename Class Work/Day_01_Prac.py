# ==========================================
# DAY 1 PYTHON PRACTICE - FULL SINGLE FILE
# ==========================================

# 1. First Python Program
print("Hello, World!")
print("I started Python today")
print()

# 2. Variables
name = "Rahim"
age = 21
city = "Dhaka"
cgpa = 3.75
is_student = True

print("Student Name:", name)
print("Age:", age)
print("City:", city)
print("CGPA:", cgpa)
print("Is Student?", is_student)
print()

# 3. Data Types
print("Data Types:")
print(type(name))        # str
print(type(age))         # int
print(type(cgpa))        # float
print(type(is_student))  # bool
print()

# 4. Integer Math
a = 10
b = 3

print("Integer Math:")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)
print()

# 5. String Example
word = "Python"

print("String Example:")
print("Word:", word)
print("First letter:", word[0])
print("Second letter:", word[1])
print("Last letter:", word[-1])
print("Length:", len(word))
print()

# 6. Boolean Example
my_age = 20

print("Boolean Example:")
print("Age greater than 18:", my_age > 18)
print("Age equal to 25:", my_age == 25)
print("Age not equal to 25:", my_age != 25)
print()

# 7. Type Casting
text_number = "25"
converted_number = int(text_number)

price_text = "199.99"
price = float(price_text)

number = 100
number_text = str(number)

print("Type Casting:")
print(converted_number + 5)
print(price)
print("Number as string:", number_text)
print("True as int:", int(True))
print("False as int:", int(False))
print()

# 8. Input and Output
user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))

print(f"Welcome, {user_name}")
print(f"Next year you will be {user_age + 1} years old")
print()

# 9. Student Profile Program
print("====================================")
print("       STUDENT PROFILE SYSTEM       ")
print("====================================")

full_name = input("Enter your full name: ")
department = input("Enter your department: ")
student_city = input("Enter your city: ")
student_age = int(input("Enter your age: "))
roll = int(input("Enter your roll number: "))
student_cgpa = float(input("Enter your CGPA: "))

scholarship_input = input("Do you have scholarship? yes/no: ")
has_scholarship = scholarship_input.lower() == "yes"

print()
print("====================================")
print("             YOUR PROFILE           ")
print("====================================")
print(f"Full Name     : {full_name}")
print(f"Department    : {department}")
print(f"City          : {student_city}")
print(f"Age           : {student_age} years")
print(f"Roll Number   : {roll}")
print(f"CGPA          : {student_cgpa}")
print(f"Scholarship   : {has_scholarship}")

if student_cgpa >= 3.5:
    print("Status        : Excellent Student!")
elif student_cgpa >= 2.5:
    print("Status        : Good Standing.")
else:
    print("Status        : Needs Improvement.")

print()
print("Profile created successfully!")
print()

