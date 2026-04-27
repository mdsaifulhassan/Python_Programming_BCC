# ==========================================
# DAY 03 - CONDITIONAL STATEMENTS
# ==========================================

# 1. Basic if statement
age = 20

if age >= 18:
    print("You are an adult.")
    print("You can vote.")

print("Program finished.")
print()


# 2. Multiple if statements
marks = int(input("Enter your exam marks: "))

if marks >= 80:
    print("Grade: A+ — Excellent!")

if marks >= 60:
    print("You have passed the exam.")

if marks < 40:
    print("You have failed. Please study harder.")

if marks == 100:
    print("Perfect score! Outstanding!")

print()


# 3. if-else statement
marks = int(input("Enter your marks: "))

if marks >= 50:
    print("Congratulations! You have PASSED.")
else:
    print("Sorry, you have FAILED.")

print()


# 4. Even or odd
number = int(input("Enter any number: "))

if number % 2 == 0:
    print(number, "is an EVEN number.")
else:
    print(number, "is an ODD number.")

print()


# 5. if-elif-else
marks = int(input("Enter your marks for grade: "))

if marks >= 80:
    print("Grade: A+")
elif marks >= 70:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Grade: F")

print()


# 6. Logical operators
age = int(input("Enter your age: "))
cgpa = float(input("Enter your CGPA: "))

if age >= 18 and cgpa >= 3.5:
    print("Eligible for scholarship.")
else:
    print("Not eligible for scholarship.")

print()


# 7. OR operator
is_student = input("Are you a student? yes/no: ").lower()
is_teacher = input("Are you a teacher? yes/no: ").lower()

if is_student == "yes" or is_teacher == "yes":
    print("You have campus access.")
else:
    print("Access denied.")

print()


# 8. NOT operator
is_raining = False

if not is_raining:
    print("Good day to go outside.")

print()


# 9. Nested if
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password == "1234":
        print("Login successful.")
    else:
        print("Wrong password.")
else:
    print("Username not found.")

print()


# 10. Practical Program - BMI Category
weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))

bmi = weight / (height ** 2)

print(f"Your BMI is: {bmi:.2f}")

if bmi < 18.5:
    print("Category: Underweight")
elif bmi < 25:
    print("Category: Normal")
elif bmi < 30:
    print("Category: Overweight")
else:
    print("Category: Obese")

print()


