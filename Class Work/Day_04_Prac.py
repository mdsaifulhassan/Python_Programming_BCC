# ==========================================
# DAY 04 - LOOPS
# ==========================================

# 1. range() examples
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(0, 10, 2)))
print(list(range(10, 0, -1)))
print()


# 2. Basic for loop
for i in range(1, 6):
    print("Number:", i)

print()


# 3. Print name 5 times
name = input("Enter your name: ")

for i in range(5):
    print(f"Hello, {name}! Repetition number {i + 1}")

print()


# 4. for loop with list
fruits = ["Apple", "Mango", "Banana", "Orange", "Litchi"]

print("Available fruits:")
for fruit in fruits:
    print("->", fruit)

print()


# 5. Sum and average using for loop
total = 0
count = 5

print("Enter 5 numbers:")

for i in range(1, count + 1):
    num = float(input(f"Number {i}: "))
    total += num

average = total / count

print(f"Sum: {total}")
print(f"Average: {average:.2f}")
print()


# 6. Even numbers
print("Even numbers from 2 to 20:")

for n in range(2, 21, 2):
    print(n, end=" ")

print("\n")


# 7. Countdown
print("Countdown:")

for n in range(10, 0, -1):
    print(n, end=" ")

print("Go!")
print()


# 8. Loop through string
word = input("Enter a word: ")

for letter in word:
    print("Letter:", letter)

print()


# 9. Count vowels
word = input("Enter a word to count vowels: ")
vowel_count = 0

for ch in word.lower():
    if ch in "aeiou":
        vowel_count += 1

print(f"Number of vowels in {word}: {vowel_count}")
print()


# 10. while loop
count = 1

while count <= 5:
    print("Count:", count)
    count += 1

print()


# 11. Password checking using while
password = ""

while password != "python123":
    password = input("Enter password: ")

print("Access granted!")
print()


# 12. break
for i in range(1, 11):
    if i == 6:
        break
    print(i)

print("Loop stopped using break.")
print()


# 13. continue
for i in range(1, 11):
    if i == 5:
        continue
    print(i)

print("Skipped 5 using continue.")
print()


# 14. pass
for i in range(1, 6):
    if i == 3:
        pass
    print(i)

print()


# 15. Nested loops
for row in range(1, 4):
    for col in range(1, 4):
        print(f"Row {row}, Column {col}")

print()


# 16. Pattern printing
rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()

print()


# 17. Multiplication table
num = int(input("Enter a number for multiplication table: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

print()


