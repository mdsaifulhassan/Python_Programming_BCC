# Assignment - Simple Result System
name = input("Enter student name: ")
bangla = float(input("Enter Bangla marks: "))
english = float(input("Enter English marks: "))
math = float(input("Enter Math marks: "))

total = bangla + english + math
average = total / 3

print("================================")
print("        STUDENT RESULT")
print("================================")
print(f"Name    : {name}")
print(f"Total   : {total}")
print(f"Average : {average:.2f}")

if average >= 80:
    grade = "A+"
elif average >= 70:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "F"

print(f"Grade   : {grade}")

if bangla >= 33 and english >= 33 and math >= 33:
    print("Status  : Passed")
else:
    print("Status  : Failed")

print("Day 03 completed successfully!")