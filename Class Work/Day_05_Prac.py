# ==========================================
# DAY 05 - LISTS
# ==========================================

# 1. Creating lists
empty_list = []
students = ["Ahmed", "Fatima", "Rahim", "Nadia", "Karim"]
marks = [85, 92, 67, 78, 55]
prices = [25.50, 180.00, 65.75, 99.99]
student_info = ["Ahmed Rahman", 22, 3.75, True, "CSE"]

print(empty_list)
print(students)
print(marks)
print(prices)
print(student_info)

chars = list("Python")
numbers = list(range(1, 11))

print(chars)
print(numbers)
print(len(students))
print()


# 2. List indexing
print(students[0])
print(students[1])
print(students[-1])
print(students[-2])

students[2] = "Rohim"
print(students)

students[-1] = "Kabir"
print(students)
print()


# 3. List slicing
marks = [85, 92, 67, 78, 55, 91, 73, 88]

print(marks[0:3])
print(marks[3:6])
print(marks[2:])
print(marks[:4])
print(marks[:])
print(marks[::2])
print(marks[::-1])

top_3 = marks[:3]
print(top_3)

marks[0:2] = [90, 95]
print(marks)
print()


# 4. List methods
students = ["Ahmed", "Fatima", "Rahim"]

students.append("Nadia")
print(students)

students.insert(1, "Karim")
print(students)

students.extend(["Sara", "Ali"])
print(students)

students.remove("Rahim")
print(students)

popped_student = students.pop()
print("Popped:", popped_student)
print(students)

students.sort()
print(students)

students.reverse()
print(students)

print("Count Ahmed:", students.count("Ahmed"))
print("Index Fatima:", students.index("Fatima"))

copy_students = students.copy()
print(copy_students)

print()


# 5. Numeric list functions
numbers = [10, 5, 30, 20, 15]

print("Length:", len(numbers))
print("Sum:", sum(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sorted:", sorted(numbers))
print("Original:", numbers)

numbers.sort()
print("After sort:", numbers)

numbers.clear()
print("After clear:", numbers)

print()


# 6. Loop through list
marks = [85, 92, 67, 78, 55]

for mark in marks:
    print("Mark:", mark)

print()


# 7. List with input
student_names = []

for i in range(5):
    name = input(f"Enter student {i + 1} name: ")
    student_names.append(name)

print("All students:", student_names)
print()


# 8. Find average marks
marks = []

for i in range(5):
    mark = float(input(f"Enter mark {i + 1}: "))
    marks.append(mark)

average = sum(marks) / len(marks)

print("Marks:", marks)
print(f"Average: {average:.2f}")
print("Highest:", max(marks))
print("Lowest:", min(marks))
print()


# 9. Nested list
student_data = [
    ["Ahmed", 85],
    ["Fatima", 92],
    ["Rahim", 67],
    ["Nadia", 78]
]

for student in student_data:
    print(f"Name: {student[0]}, Marks: {student[1]}")

print()


# 10. List comprehension
squares = [x ** 2 for x in range(1, 11)]
print("Squares:", squares)

even_numbers = [x for x in range(1, 21) if x % 2 == 0]
print("Even numbers:", even_numbers)

print()


