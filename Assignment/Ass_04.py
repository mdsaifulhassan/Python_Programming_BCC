# Assignment - Number Guessing Game
secret_number = 7
attempts = 0

while True:
    guess = int(input("Guess the number between 1 and 10: "))
    attempts += 1

    if guess == secret_number:
        print("Correct guess!")
        break
    elif guess < secret_number:
        print("Too low.")
    else:
        print("Too high.")

print(f"You guessed it in {attempts} attempts.")
print("Day 04 completed successfully!")

