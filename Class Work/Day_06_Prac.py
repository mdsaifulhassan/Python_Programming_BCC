# ==========================================
# DAY 06 - TUPLE, SET, DICTIONARY
# ==========================================

# 1. Tuple creation
empty_tuple = ()
coordinates = (23.8103, 90.4125)
rgb_red = (255, 0, 0)
weekdays = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

print(coordinates)
print(type(coordinates))
print(rgb_red)
print(weekdays)

student_record = "Ahmed Rahman", 22, 3.75, "CSE"
print(student_record)

one_item = (42,)
not_tuple = (42)

print(type(one_item))
print(type(not_tuple))

from_list = tuple([10, 20, 30])
from_str = tuple("Python")
from_range = tuple(range(1, 6))

print(from_list)
print(from_str)
print(from_range)
print()


# 2. Tuple indexing and slicing
colours = ("Red", "Green", "Blue")

print(colours[0])
print(colours[-1])
print(colours[1:])
print(len(colours))
print("Red" in colours)

for colour in colours:
    print(colour)

print()


# 3. Tuple unpacking
coordinates = (23.8103, 90.4125)
latitude, longitude = coordinates

print(f"Lat: {latitude}, Long: {longitude}")

student = ("Ahmed Rahman", 22, 3.75, "CSE")
name, age, cgpa, dept = student

print(f"{name} is {age} years old, studying {dept}")

a, b = 10, 20
a, b = b, a

print(f"a={a}, b={b}")

first, *middle, last = (1, 2, 3, 4, 5)
print(first)
print(middle)
print(last)

print()


# 4. Tuple methods
numbers = (3, 1, 4, 1, 5, 9, 2, 6, 5, 5)

print(numbers.count(5))
print(numbers.index(4))
print(len(numbers))
print(min(numbers))
print(max(numbers))
print(sum(numbers))
print(sorted(numbers))

print()


# 5. Set creation
fruits = {"mango", "banana", "apple", "mango"}
print(fruits)

numbers = set([1, 2, 3, 3, 4, 4, 5])
print(numbers)

empty_set = set()
print(type(empty_set))

print()


# 6. Set methods
fruits.add("orange")
print(fruits)

fruits.remove("banana")
print(fruits)

fruits.discard("grape")
print(fruits)

print("mango" in fruits)

print()


# 7. Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)
print("Symmetric Difference:", a ^ b)

print()


# 8. Dictionary creation
student = {
    "name": "Ahmed",
    "age": 22,
    "dept": "CSE",
    "cgpa": 3.75
}

print(student)
print(student["name"])
print(student["cgpa"])

print()


# 9. Dictionary methods
student["city"] = "Dhaka"
print(student)

student["cgpa"] = 3.90
print(student)

print(student.get("email", "Not found"))
print(student.keys())
print(student.values())
print(student.items())

for key, value in student.items():
    print(f"{key}: {value}")

student.pop("city")
print(student)

print()


# 10. Nested dictionary
students = {
    101: {"name": "Ahmed", "cgpa": 3.75},
    102: {"name": "Fatima", "cgpa": 3.90},
    103: {"name": "Rahim", "cgpa": 2.80}
}

for roll, info in students.items():
    print(f"Roll: {roll}, Name: {info['name']}, CGPA: {info['cgpa']}")

print()


