# ==========================================
# DAY 2 PYTHON PRACTICE - FULL SINGLE FILE
# Operators & Strings
# Based on Day 2 PDF
# ==========================================

# 1. Arithmetic Operators
print("===== ARITHMETIC OPERATORS =====")

a = 17
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

number = 27
print("Even/Odd:", "Even" if number % 2 == 0 else "Odd")
print()


# 2. Comparison Operators
print("===== COMPARISON OPERATORS =====")

x = 10
y = 20

print("x == y:", x == y)
print("x != y:", x != y)
print("x > y:", x > y)
print("x < y:", x < y)
print("x >= 10:", x >= 10)
print("x <= 5:", x <= 5)
print()


# 3. Logical Operators
print("===== LOGICAL OPERATORS =====")

age = 22
cgpa = 3.8

if age >= 18 and cgpa >= 3.5:
    print("Eligible for scholarship!")

is_student = True
is_teacher = False

if is_student or is_teacher:
    print("You have campus access.")

is_raining = False

if not is_raining:
    print("Good day to go outside!")
print()


# 4. Assignment Operators
print("===== ASSIGNMENT OPERATORS =====")

score = 100
score += 10
print("After += :", score)

score -= 5
print("After -= :", score)

score *= 2
print("After *= :", score)

score //= 3
print("After //= :", score)

score %= 9
print("After %= :", score)

score **= 2
print("After **= :", score)
print()


# 5. Identity and Membership Operators
print("===== IDENTITY & MEMBERSHIP OPERATORS =====")

list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print("list1 == list2:", list1 == list2)
print("list1 is list2:", list1 is list2)
print("list1 is list3:", list1 is list3)

fruits = ["mango", "banana", "litchi"]
print("mango in fruits:", "mango" in fruits)
print("apple not in fruits:", "apple" not in fruits)

email = "ahmed@gmail.com"
print("@ in email:", "@" in email)
print(".com in email:", ".com" in email)
print()


# 6. Bitwise Operators
print("===== BITWISE OPERATORS =====")

p = 6
q = 3

print("p & q:", p & q)
print("p | q:", p | q)
print("p ^ q:", p ^ q)
print("~p:", ~p)
print("p << 1:", p << 1)
print("p >> 1:", p >> 1)
print()


# 7. String Creation
print("===== STRING CREATION =====")

name1 = 'Ahmed Rahman'
name2 = "Fatima Begum"

poem = '''Roses are red,
Violets are blue,
Python is great,
And so are you!'''

address = """House 12, Road 5,
Dhanmondi,
Dhaka 1205"""

print(name1)
print(name2)
print(poem)
print(address)
print()


# 8. Escape Characters
print("===== ESCAPE CHARACTERS =====")

print("Line 1\nLine 2\nLine 3")
print("Name:\tAhmed")
print("C:\\Users\\Ahmed")
print('It\'s a beautiful day!')
print("He said \"Hello!\"")

path = r"C:\Users\Ahmed\Desktop"
print(path)
print()


# 9. String Length and Basic Operations
print("===== STRING LENGTH & BASIC OPERATIONS =====")

text = "Hello, Bangladesh!"
print("Length:", len(text))

first = "Ahmed"
last = "Rahman"
full_name = first + " " + last
print("Full Name:", full_name)

border = "=" * 30
print(border)

sentence = "I love Python programming"
print("Python in sentence:", "Python" in sentence)
print("Java in sentence:", "Java" in sentence)
print()


# 10. Indexing
print("===== STRING INDEXING =====")

word = "PYTHON"

print("First character:", word[0])
print("Second character:", word[1])
print("Last character:", word[-1])
print("Second last character:", word[-2])
print()


# 11. Slicing
print("===== STRING SLICING =====")

text = "Hello, Bangladesh!"

print("First 5 chars:", text[0:5])
print("From index 7:", text[7:])
print("Before index 5:", text[:5])
print("Full string:", text[:])
print("Last 10 chars:", text[-10:])
print("Reverse string:", text[::-1])

student_id = "CSE2024001"
dept = student_id[:3]
year = student_id[3:7]
roll = student_id[7:]

print(f"Dept: {dept}, Year: {year}, Roll: {roll}")
print()


# 12. String Methods
print("===== STRING METHODS =====")

sample = "hello, bangladesh! WELCOME to PYTHON."

print("Upper:", sample.upper())
print("Lower:", sample.lower())
print("Title:", sample.title())
print("Capitalize:", sample.capitalize())
print("Swapcase:", sample.swapcase())

sentence = "Python is fun and Python is powerful"
print("Find Python:", sentence.find("Python"))
print("Find Java:", sentence.find("Java"))
print("Count Python:", sentence.count("Python"))
print("Starts with Python:", sentence.startswith("Python"))
print("Ends with powerful:", sentence.endswith("powerful"))

dirty = "   Hello, World!   "
print("Strip:", dirty.strip())
print("Left Strip:", dirty.lstrip())
print("Right Strip:", dirty.rstrip())

message = "I love Java. Java is great."
print("Replace:", message.replace("Java", "Python"))

csv_line = "Ahmed,CSE,3.75,Dhaka"
data = csv_line.split(",")
print("Split:", data)

words = ["Python", "is", "awesome"]
print("Join:", " ".join(words))

print("Ahmed".isalpha())
print("12345".isdigit())
print("Ahmed123".isalnum())
print("PYTHON".isupper())
print("python".islower())

title = "RESULT CARD"
print(title.center(40, "="))

roll = "7"
print("Roll:", roll.zfill(4))
print()


# 13. String Immutability
print("===== STRING IMMUTABILITY =====")

original = "hello world"
result = original.upper()

print("Original:", original)
print("Result:", result)

student_name = "ahmed rahman"
student_name = student_name.title()
print("Updated Name:", student_name)

messy_input = "   AHMED RAHMAN   "
clean = messy_input.strip().lower().title()
print("Clean Name:", clean)
print()


# 14. String Formatting
print("===== STRING FORMATTING =====")

student = "Ahmed"
student_age = 22
marks = 87.5
city = "Dhaka"

print(f"Hello, {student}!")
print(f"{student} is {student_age} years old and lives in {city}.")
print(f"Next year age: {student_age + 1}")
print(f"Marks with 2 decimals: {marks:.2f}")
print(f"Score percentage: {0.875:.1%}")
print(f"Roll formatted: {7:04d}")

print("Hello, {}! You are {} years old.".format(student, student_age))
print("Name: %s, Age: %d, Marks: %.2f" % (student, student_age, marks))
print()


# 15. Report Card Example
print("===== STUDENT RESULT REPORT =====")

students = [
    ("Ahmed Rahman", "CSE", 87.5),
    ("Fatima Begum", "EEE", 92.0),
    ("Rahim Uddin", "BBA", 67.3),
    ("Nadia Islam", "CSE", 78.9),
    ("Karim Sheikh", "EEE", 55.0),
]

print(f"{'=' * 55}")
print(f"{'STUDENT RESULT REPORT':^55}")
print(f"{'=' * 55}")
print(f"{'Name':<18} {'Dept':<6} {'Marks':>6} {'Grade':<6} Status")
print(f"{'-' * 55}")

for name, dept, marks in students:
    grade = "A+" if marks >= 85 else "A" if marks >= 75 else "B" if marks >= 65 else "C" if marks >= 50 else "F"
    status = "Pass" if marks >= 50 else "Fail"
    print(f"{name:<18} {dept:<6} {marks:>6.1f} {grade:<6} {status}")

all_marks = [m for _, _, m in students]

print(f"{'=' * 55}")
print(f"Class Average: {sum(all_marks) / len(all_marks):.1f}")
print(f"Highest Score: {max(all_marks):.1f}")
print(f"Pass Rate: {sum(1 for m in all_marks if m >= 50) / len(all_marks):.1%}")
print()


# 16. Capstone Program - Text Analyser
print("===== TEXT ANALYSER =====")

text = input("Enter your text to analyse: ")

if not text.strip():
    print("Empty text provided!")
else:
    words = text.split()
    word_count = len(words)
    char_count = len(text)
    char_no_spaces = len(text.replace(" ", ""))
    sentences = text.count(".") + text.count("!") + text.count("?")
    letters = sum(1 for c in text if c.isalpha())
    digits = sum(1 for c in text if c.isdigit())
    spaces = text.count(" ")
    unique_words = set(w.lower().strip(".,!?") for w in words)
    reversed_text = text[::-1]

    width = 45

    print(f"{'=' * width}")
    print(f"{'TEXT ANALYSIS REPORT':^{width}}")
    print(f"{'=' * width}")
    print(f"{'Original Text':<22}: {text[:30]}{'...' if len(text) > 30 else ''}")
    print(f"{'Uppercase':<22}: {text.upper()[:30]}")
    print(f"{'Reversed':<22}: {reversed_text[:30]}")
    print(f"{'First 10 chars':<22}: {text[:10]}")
    print(f"{'Last 10 chars':<22}: {text[-10:]}")
    print(f"{'-' * width}")
    print(f"{'Total characters':<22}: {char_count}")
    print(f"{'Chars no spaces':<22}: {char_no_spaces}")
    print(f"{'Word count':<22}: {word_count}")
    print(f"{'Unique words':<22}: {len(unique_words)}")
    print(f"{'Sentences':<22}: {sentences}")
    print(f"{'Letters':<22}: {letters}")
    print(f"{'Digits':<22}: {digits}")
    print(f"{'Spaces':<22}: {spaces}")

    if word_count > 0:
        print(f"{'Avg word length':<22}: {char_no_spaces / word_count:.1f}")

    print(f"{'=' * width}")
print()


