# Assignment - Personal Diary Program
import os
while True:
    print("\n===== PERSONAL DIARY =====")
    print("1. Add diary entry")
    print("2. Read diary")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        entry = input("Write your diary entry: ")

        with open("diary.txt", "a") as file:
            file.write(entry + "\n")

        print("Diary entry saved.")

    elif choice == "2":
        if os.path.exists("diary.txt"):
            with open("diary.txt", "r") as file:
                diary_content = file.read()

            print("\nYour Diary:")
            print(diary_content)
        else:
            print("No diary found.")

    elif choice == "3":
        print("Exiting diary.")
        break

    else:
        print("Invalid choice.")

print("Day 08 completed successfully!")