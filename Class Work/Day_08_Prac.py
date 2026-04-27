# ==========================================
# DAY 08 - FILE HANDLING
# ==========================================

import os


# 1. Writing to a file
with open("students.txt", "w") as file:
    file.write("Ahmed Rahman,85\n")
    file.write("Fatima Begum,92\n")
    file.write("Rahim Uddin,67\n")
    file.write("Nadia Islam,78\n")
    file.write("Karim Sheikh,55\n")

print("students.txt created successfully.")
print()


# 2. Reading full file
with open("students.txt", "r") as file:
    content = file.read()

print("Full file content:")
print(content)
print()


# 3. Reading one line at a time
with open("students.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()

print("First line:", line1.strip())
print("Second line:", line2.strip())
print()


# 4. readlines()
with open("students.txt", "r") as file:
    lines = file.readlines()

print("All lines as list:")
print(lines)
print()


# 5. Loop through file
print("Loop through file:")

with open("students.txt", "r") as file:
    for line in file:
        print(line.strip())

print()


# 6. Append to file
with open("students.txt", "a") as file:
    file.write("Sara Khan,88\n")

print("New student appended.")
print()


# 7. Read again after append
with open("students.txt", "r") as file:
    print(file.read())

print()


# 8. Writing multiple lines
lines_to_write = [
    "Python is easy.\n",
    "File handling is useful.\n",
    "We can read and write files.\n"
]

with open("notes.txt", "w") as file:
    file.writelines(lines_to_write)

print("notes.txt created.")
print()


# 9. Count characters, words, and lines
with open("notes.txt", "r") as file:
    text = file.read()

char_count = len(text)
word_count = len(text.split())
line_count = text.count("\n")

print("File Analysis:")
print("Characters:", char_count)
print("Words:", word_count)
print("Lines:", line_count)
print()


# 10. Search in file
search_word = input("Enter word to search in notes.txt: ")

if search_word.lower() in text.lower():
    print(f"'{search_word}' found in file.")
else:
    print(f"'{search_word}' not found in file.")

print()


# 11. Check if file exists
if os.path.exists("students.txt"):
    print("students.txt exists.")
else:
    print("students.txt does not exist.")

print()


# 12. Rename file
if os.path.exists("notes.txt"):
    os.rename("notes.txt", "python_notes.txt")
    print("notes.txt renamed to python_notes.txt.")
else:
    print("notes.txt not found.")

print()


# 13. Delete file example
# Uncomment only if you want to delete the file

# if os.path.exists("python_notes.txt"):
#     os.remove("python_notes.txt")
#     print("python_notes.txt deleted.")
# else:
#     print("File not found.")

print()


# 14. Practical Program - Student Marks File Processor
with open("students.txt", "r") as file:
    student_lines = file.readlines()

print("================================")
print("       STUDENT MARKS REPORT")
print("================================")

total_marks = 0
student_count = 0
highest_mark = 0
highest_student = ""

for line in student_lines:
    line = line.strip()

    if line:
        name, mark = line.split(",")
        mark = float(mark)

        total_marks += mark
        student_count += 1

        if mark > highest_mark:
            highest_mark = mark
            highest_student = name

        status = "Pass" if mark >= 50 else "Fail"

        print(f"{name:<20} {mark:>6.1f} {status}")

average = total_marks / student_count

print("--------------------------------")
print(f"Total Students : {student_count}")
print(f"Average Marks  : {average:.2f}")
print(f"Highest Mark   : {highest_student} - {highest_mark}")
print()


