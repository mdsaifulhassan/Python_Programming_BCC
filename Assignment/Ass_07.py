# Assignment - Student Result System with Functions
def get_average(marks_list):
    return sum(marks_list) / len(marks_list)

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
    
def get_status(marks_list):
    for mark in marks_list:
        if mark < 33:
            return "Failed"
    return "Passed"


def print_result(name, marks_list):
    total = sum(marks_list)
    average = get_average(marks_list)
    grade = calculate_grade(average)
    status = get_status(marks_list)

    print("================================")
    print("        STUDENT RESULT")
    print("================================")
    print(f"Name    : {name}")
    print(f"Total   : {total}")
    print(f"Average : {average:.2f}")
    print(f"Grade   : {grade}")
    print(f"Status  : {status}")


student_name = input("Enter student name: ")

subject_marks = []

for i in range(3):
    mark = float(input(f"Enter subject {i + 1} marks: "))
    subject_marks.append(mark)

print_result(student_name, subject_marks)

print("Day 07 completed successfully!")